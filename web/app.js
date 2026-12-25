"use strict";

const TYPE_LABEL = { mcq: "Multiple choice", bigo: "Big-O", flashcard: "Flash card", fill: "Fill in the blanks" };
const app = document.getElementById("app");
let data = null;        // payload from /api/today
let idx = 0;            // current question index
let revealed = false;   // flashcard: back side showing
let view = "lesson";    // lesson | quiz | summary | path | read
let reading = null;     // lesson opened from the learning path

// ---------- text helpers (everything is escaped before any markup is added) ----------
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const titleOf = (slug) => ((data && data.path.find((l) => l.slug === slug)) || { title: slug }).title;
const inline = (s) => esc(s).split(/(`[^`]+`)/).map((part) => (part.startsWith("`") && part.length > 1
  ? `<code>${part.slice(1, -1)}</code>`
  : part.replace(/\[\[([a-z0-9-]+)(?:\|[^\]]+)?\]\]/g, (m, slug) => `<a href="#" data-lesson="${slug}">${esc(titleOf(slug))}</a>`)
    .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/\*([^*\n]+)\*/g, "<em>$1</em>"))).join("");

// The small markdown subset used by lessons and explanations: headings, lists, fences, paragraphs.
function md(text) {
  const lines = String(text || "").split("\n");
  const out = [];
  let para = [], list = null;
  const flush = () => {
    if (para.length) out.push(`<p>${inline(para.join(" "))}</p>`);
    if (list) out.push(`<${list.tag}>${list.items.map((i) => `<li>${inline(i)}</li>`).join("")}</${list.tag}>`);
    para = [];
    list = null;
  };
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    if (line.startsWith("```")) {
      flush();
      const code = [];
      while (++i < lines.length && !lines[i].startsWith("```")) code.push(lines[i]);
      out.push(codeBlock(code.join("\n")));
      continue;
    }
    const heading = line.match(/^##+\s+(.*)/);
    if (heading) { flush(); out.push(`<h3>${inline(heading[1])}</h3>`); continue; }
    const item = line.match(/^(?:(-)|\d+\.)\s+(.*)/);
    if (item) {
      const tag = item[1] ? "ul" : "ol";
      if (para.length || (list && list.tag !== tag)) flush();
      list = list || { tag, items: [] };
      list.items.push(item[2]);
    } else if (!line.trim()) flush();
    else if (list && /^\s/.test(line)) list.items[list.items.length - 1] += " " + line.trim();
    else {
      if (list) flush();
      para.push(line.trim());
    }
  }
  flush();
  return out.join("");
}
const fmtTime = (hhmm) => { const [h, m] = hhmm.split(":").map(Number); return new Date(2000, 0, 1, h, m).toLocaleTimeString([], { hour: "numeric", minute: "2-digit" }); };
const codeBlock = (code) => (code ? `<pre class="code"><code>${esc(code)}</code></pre>` : "");
const norm = (s) => s.replace(/\s+/g, "").replace(/'/g, '"');

// ---------- API ----------
async function api(path, body) {
  const res = await fetch(path, body ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) } : {});
  if (!res.ok) throw new Error((await res.json()).error || res.statusText);
  return res.json();
}
async function submit(q, correct, response) {
  try {
    data = await api("/api/answer", { id: q.id, correct, response });
  } catch (err) {
    if (err instanceof TypeError) return showOffline(); // fetch couldn't reach the server
    return location.reload(); // the server refused, e.g. the tab was left open overnight
  }
  render();
}

// Stay on the page: reloading with no server would replace it with the browser's error screen.
function showOffline() {
  if (!document.getElementById("offline")) {
    app.insertAdjacentHTML("afterbegin", `<div id="offline" class="banner bad" role="alert">The app isn't running, so that didn't go through. In a terminal, run <code>python3 learn.py</code> in the learn-algorithms folder, then try again here.</div>`);
  }
  document.getElementById("offline").scrollIntoView({ block: "nearest" });
}

// ---------- chrome ----------
function renderChrome() {
  document.getElementById("date").textContent = new Date(data.date + "T12:00:00").toLocaleDateString(undefined, { weekday: "long", month: "short", day: "numeric" });
  const s = data.stats.streak;
  document.getElementById("streak").textContent = s ? `🔥 ${s}-day streak` : "";
  document.querySelectorAll("nav button").forEach((b) => {
    b.classList.toggle("on", (b.dataset.nav === "path") === (view === "path" || view === "read"));
  });
  const showDots = view === "quiz" || view === "summary";
  document.getElementById("dots").innerHTML = !showDots ? "" : data.questions.map((q, i) => {
    const r = data.results[q.id];
    return `<div class="dot ${r ? (r.correct ? "ok" : "bad") : i === idx ? "now" : ""}"></div>`;
  }).join("");
}

const verdict = (ok) => `<div class="banner ${ok ? "ok" : "bad"}">${ok ? "Correct" : "Not quite"}</div>`;
const explain = (q) => `<div class="explain"><div class="label">Explanation</div>${md(q.explanation)}</div>`;
const nextBtn = () => `<div class="actions"><button class="primary" id="next">${idx === data.questions.length - 1 ? "See results" : "Next question"} →</button></div><div class="kbd">Press Enter to continue</div>`;

function head(q, n) {
  return `<div class="tags"><span>Question ${n} of ${data.questions.length}</span><span class="tag type">${TYPE_LABEL[q.type]}</span><span class="tag">${esc(q.topic)}</span>${data.review.includes(q.id) ? '<span class="tag">Review of an earlier miss</span>' : ""}<a href="#" class="back" data-go="lesson">Back to lesson</a></div>`;
}

// ---------- question renderers ----------
function renderChoice(q, res) {
  const letters = "ABCDEFG";
  const buttons = q.choices.map((c, i) => {
    let cls = "";
    if (res) cls = i === q.answer ? "correct" : i === res.response ? "wrong" : "";
    return `<button class="choice ${cls}" data-i="${i}" ${res ? "disabled" : ""}><span class="key">${letters[i]}</span><span>${inline(c)}</span></button>`;
  }).join("");
  let html = `<h2>${inline(q.prompt)}</h2>${codeBlock(q.code)}<div class="choices">${buttons}</div>`;
  if (res) html += verdict(res.correct) + explain(q) + nextBtn();
  else html += `<div class="kbd">Press ${q.choices.map((_, i) => i + 1).join(" / ")} to answer</div>`;
  return html;
}

function renderCard(q, res) {
  if (res) {
    return `<div class="flash-front">${inline(q.front)}</div>${verdict(res.correct).replace("Correct", "Marked as known").replace("Not quite", "Marked for review")}
      <p><strong>${inline(q.back)}</strong></p>${explain(q)}${nextBtn()}`;
  }
  if (!revealed) {
    return `<div class="flash-front">${inline(q.front)}</div><p class="hint">Try to recall the answer, then reveal it.</p>
      <div class="actions"><button class="primary" id="reveal">Show answer</button></div><div class="kbd">Press Space to reveal</div>`;
  }
  return `<div class="flash-front">${inline(q.front)}</div>
    <div class="banner" style="background:var(--code-bg)"><strong>${inline(q.back)}</strong></div>${explain(q)}
    <div class="actions"><button class="ghost ok" id="knew">I knew it (1)</button><button class="ghost bad" id="missed">I missed it (2)</button></div>`;
}

function renderFill(q, res) {
  const html = esc(q.code).replace(/___(\d+)___/g, (m, n) => {
    const spec = q.blanks[n];
    const width = Math.max(6, ...spec.answers.map((a) => a.length)) + 3;
    let cls = "", val = "";
    if (res) {
      val = (res.response && res.response[n]) || "";
      cls = spec.answers.some((a) => norm(a) === norm(val)) ? "ok" : "bad";
    }
    return `<input class="blank ${cls}" data-n="${n}" size="${width}" value="${esc(val)}" ${res ? "disabled" : ""} spellcheck="false" autocomplete="off" autocapitalize="off" aria-label="Blank ${n}">`;
  });
  let out = `<h2>${inline(q.prompt)}</h2><pre class="code">${html}</pre>`;
  if (!res) return out + `<div class="actions"><button class="primary" id="check">Check answers</button></div><div class="kbd">Whitespace doesn't matter. Press Enter to check.</div>`;
  const wrong = Object.keys(q.blanks).filter((n) => !q.blanks[n].answers.some((a) => norm(a) === norm((res.response || {})[n] || "")));
  out += verdict(res.correct);
  wrong.forEach((n) => { out += `<p class="expected">Blank ${n}: expected <code>${esc(q.blanks[n].answers[0])}</code></p>`; });
  out += `<p class="label hint">Complete solution</p>${codeBlock(q.solution)}${explain(q)}${nextBtn()}`;
  return out;
}

// ---------- screens ----------
function renderQuestion() {
  const q = data.questions[idx];
  const res = data.results[q.id];
  const body = q.type === "flashcard" ? renderCard(q, res) : q.type === "fill" ? renderFill(q, res) : renderChoice(q, res);
  app.innerHTML = `<div class="card">${head(q, idx + 1)}${body}</div>`;

  app.querySelectorAll(".choice").forEach((b) => b.addEventListener("click", () => {
    const i = Number(b.dataset.i);
    submit(q, i === q.answer, i);
  }));
  const on = (id, fn) => { const el = document.getElementById(id); if (el) el.addEventListener("click", fn); };
  on("next", next);
  on("reveal", () => { revealed = true; render(); });
  on("knew", () => submit(q, true, "knew"));
  on("missed", () => submit(q, false, "missed"));
  on("check", () => checkFill(q));
  const first = app.querySelector("input.blank:not(:disabled)");
  if (first) first.focus();
}

function checkFill(q) {
  const response = {};
  let all = true;
  app.querySelectorAll("input.blank").forEach((inp) => {
    const n = inp.dataset.n;
    response[n] = inp.value;
    if (!q.blanks[n].answers.some((a) => norm(a) === norm(inp.value))) all = false;
  });
  submit(q, all, response);
}

function next() {
  revealed = false;
  if (idx < data.questions.length - 1) idx += 1;
  else idx = data.questions.length; // render() switches to the summary
  render();
}

function conceptMap(lesson) {
  const { builds_on: before, leads_to: after, related, ideas } = lesson.map;
  const rows = Math.max(before.length, after.length, 1);
  const height = rows * 44 + 22;
  const y = (i, n) => 26 + i * 44 + ((rows - n) * 44) / 2;
  const short = (t) => (t.length > 31 ? t.slice(0, 30) + "…" : t);
  const node = (x, top, l, cls) => `<g class="node ${cls}" ${cls ? "" : `data-lesson="${l.slug}" tabindex="0"`}><title>${esc(l.title)}</title><rect x="${x}" y="${top}" width="212" height="34" rx="8"/><text x="${x + 106}" y="${top + 21}">${esc(short(l.title))}</text></g>`;
  const mid = y(0, 1);
  let svg = `<svg class="map" viewBox="0 0 720 ${height}" role="img" aria-label="How ${esc(lesson.title)} connects to other topics">`;
  if (before.length) svg += `<text class="col" x="106" y="14">Builds on</text>`;
  if (after.length) svg += `<text class="col" x="614" y="14">Leads to</text>`;
  before.forEach((l, i) => { svg += `<path d="M213 ${y(i, before.length) + 17} C 232 ${y(i, before.length) + 17}, 232 ${mid + 17}, 253 ${mid + 17}"/>`; });
  after.forEach((l, i) => { svg += `<path d="M467 ${mid + 17} C 488 ${mid + 17}, 488 ${y(i, after.length) + 17}, 507 ${y(i, after.length) + 17}"/>`; });
  before.forEach((l, i) => { svg += node(1, y(i, before.length), l, ""); });
  svg += node(254, mid, lesson, "current");
  after.forEach((l, i) => { svg += node(507, y(i, after.length), l, ""); });
  svg += "</svg>";
  const also = related.length ? `<p class="hint">Also connected: ${related.map((l) => `<a href="#" data-lesson="${l.slug}">${esc(l.title)}</a>`).join(", ")}</p>` : "";
  const key = ideas.length ? `<h3>Key ideas to remember</h3><ul>${ideas.map((t) => `<li>${inline(t)}</li>`).join("")}</ul>` : "";
  return `<h3>Where this fits</h3>${svg}${also}${key}`;
}

function deeper(lesson) {
  const row = (text) => `<div class="copy"><code>${esc(text)}</code><button class="ghost" data-copy="${esc(text)}">Copy</button></div>`;
  return `<div class="deeper"><strong>Dig deeper with Understand Anything</strong>
    <p class="hint">Open Claude Code on this folder, then paste the command.</p>
    ${row(data.lessons_dir)}${row(lesson.command)}</div>`;
}

function renderLesson(lesson, fromPath) {
  const answered = Object.keys(data.results).length;
  const action = fromPath ? `<button class="ghost" data-go="path">← Learning path</button>`
    : data.completed ? `<button class="primary" data-go="summary">See today's results</button>`
    : `<button class="primary" data-go="quiz">${answered ? "Back to the questions" : "Check my understanding"} →</button>`;
  const note = !fromPath && data.weekend ? `<p class="hint">It's the weekend, so no notification today. This is a bonus session.</p>` : "";
  app.innerHTML = `<div class="card">
    <div class="tags"><span>Topic ${lesson.number} of ${lesson.total}</span><span class="tag type">${esc(lesson.module)}</span></div>
    ${note}<h2 class="title">${esc(lesson.title)}</h2>
    <div class="lesson">${md(lesson.body)}${conceptMap(lesson)}</div>
    ${deeper(lesson)}
    <div class="actions">${action}</div>
    ${!fromPath && !data.completed ? `<p class="kbd">${data.questions.length} questions follow. Read at your own pace first.</p>` : ""}</div>`;
}

function renderPath() {
  let module = "", html = "";
  data.path.forEach((l, i) => {
    if (l.module !== module) {
      module = l.module;
      html += `${i ? "</ul>" : ""}<h3>${esc(module)}</h3><ul class="review">`;
    }
    const today = l.slug === data.lesson.slug;
    html += `<li><span class="mark ${l.done ? "ok" : ""}">${l.done ? "✓" : today ? "▶" : "·"}</span><a href="#" data-lesson="${l.slug}">${i + 1}. ${esc(l.title)}</a><span class="t">${today ? "today" : l.done ? "done " + esc(l.done) : ""}</span></li>`;
  });
  app.innerHTML = `<div class="card"><h2>Learning path</h2>
    <p class="hint">One topic each workday. ${data.stats.topics_done} of ${data.stats.topics_total} finished. Open any lesson to reread it.</p>${html}</ul></div>`;
}

function renderSummary() {
  const qs = data.questions;
  const right = qs.filter((q) => data.results[q.id].correct).length;
  const s = data.stats;
  const acc = s.answered ? Math.round((100 * s.correct) / s.answered) : 0;
  const msg = right === qs.length ? "You've got this one." : right >= qs.length - 1 ? "Solid. Reread the part you missed." : "Worth a second read. Missed questions come back later.";
  const rows = qs.map((q) => {
    const ok = data.results[q.id].correct;
    const title = q.type === "flashcard" ? q.front : q.code ? `${q.prompt} (${q.code.split("\n")[0].trim()})` : q.prompt;
    return `<li><span class="mark ${ok ? "ok" : "bad"}">${ok ? "✓" : "✗"}</span><span>${inline(title.length > 90 ? title.slice(0, 90) + "…" : title)}</span><span class="t">${esc(q.topic)}</span></li>`;
  }).join("");
  app.innerHTML = `<div class="card">
    <div class="tags"><span>${esc(data.lesson.title)}</span></div>
    <div class="score">${right} / ${qs.length}</div><p>${msg}</p>
    <ul class="review">${rows}</ul>
    <div class="stats">
      <div class="stat"><b>${s.streak}</b><span>workday streak</span></div>
      <div class="stat"><b>${s.topics_done}/${s.topics_total}</b><span>topics finished</span></div>
      <div class="stat"><b>${acc}%</b><span>lifetime accuracy</span></div>
    </div>
    ${deeper(data.lesson)}
    <div class="actions"><button class="ghost" id="review">Review explanations</button><button class="ghost" data-go="lesson">Reread the lesson</button></div>
    <p class="hint">Next: ${esc(data.next_title)}, next workday at ${fmtTime(data.time)}.</p></div>`;
  document.getElementById("review").addEventListener("click", () => { view = "quiz"; idx = 0; render(); });
}

function render() {
  if (view === "quiz" && idx >= data.questions.length) view = "summary";
  renderChrome();
  if (view === "lesson") return renderLesson(data.lesson, false);
  if (view === "read") return renderLesson(reading, true);
  if (view === "path") return renderPath();
  if (view === "summary") return renderSummary();
  renderQuestion();
}

function go(target) {
  view = target;
  if (target === "quiz") {
    const open = data.questions.findIndex((q) => !data.results[q.id]);
    idx = open === -1 ? data.questions.length : open;
    revealed = false;
  }
  render();
  window.scrollTo(0, 0);
}

async function openLesson(slug) {
  if (slug === data.lesson.slug) return go("lesson");
  try {
    reading = await api(`/api/lesson?slug=${encodeURIComponent(slug)}`);
  } catch (err) {
    return showOffline();
  }
  go("read");
}

async function copy(button) {
  try {
    await navigator.clipboard.writeText(button.dataset.copy);
    button.textContent = "Copied";
  } catch (err) {
    window.getSelection().selectAllChildren(button.previousElementSibling);
    button.textContent = "Press Cmd/Ctrl+C";
  }
}

document.addEventListener("click", (e) => {
  if (!data) return;
  const el = e.target.closest("[data-lesson], [data-go], [data-nav], [data-copy]");
  if (!el) return;
  e.preventDefault();
  if (el.dataset.lesson) openLesson(el.dataset.lesson);
  else if (el.dataset.copy) copy(el);
  else if (el.dataset.go) go(el.dataset.go);
  else go(el.dataset.nav === "path" ? "path" : data.completed ? "summary" : "lesson");
});

document.addEventListener("keydown", (e) => {
  if (!data || view !== "quiz" || idx >= data.questions.length || e.metaKey || e.ctrlKey || e.altKey) return;
  const q = data.questions[idx];
  const res = data.results[q.id];
  const typing = e.target.tagName === "INPUT";
  if (e.key === "Enter" && q.type === "fill" && !res) { e.preventDefault(); return checkFill(q); }
  if (typing) return;
  if (res && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); return next(); }
  if (res) return;
  if (q.type === "flashcard") {
    if (!revealed && (e.key === " " || e.key === "Enter")) { e.preventDefault(); revealed = true; return render(); }
    if (revealed && e.key === "1") return submit(q, true, "knew");
    if (revealed && e.key === "2") return submit(q, false, "missed");
  } else if (q.type === "mcq" || q.type === "bigo") {
    const i = Number(e.key) - 1;
    if (i >= 0 && i < q.choices.length) submit(q, i === q.answer, i);
  }
});

(async function init() {
  try {
    data = await api("/api/today");
    go(data.completed ? "summary" : Object.keys(data.results).length ? "quiz" : "lesson");
  } catch (err) {
    app.innerHTML = `<div class="card"><h2>Couldn't load today's lesson</h2><p>${esc(err.message)}</p></div>`;
  }
})();
