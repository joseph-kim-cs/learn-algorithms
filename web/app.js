"use strict";

const TYPE_LABEL = { mcq: "Multiple choice", bigo: "Big-O", flashcard: "Flash card", fill: "Fill in the blanks" };
const app = document.getElementById("app");
let data = null;        // payload from /api/today
let idx = 0;            // current question index
let revealed = false;   // flashcard: back side showing

// ---------- text helpers (everything is escaped before any markup is added) ----------
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const inline = (s) => esc(s).split(/(`[^`]+`)/).map((part) => (part.startsWith("`") && part.length > 1
  ? `<code>${part.slice(1, -1)}</code>`
  : part.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/\*([^*\n]+)\*/g, "<em>$1</em>"))).join("").replace(/\n/g, "<br>");
function fmt(text) {
  if (!text) return "";
  return text.split("```").map((part, i) => {
    if (i % 2) return `<pre class="code"><code>${esc(part.replace(/^\n/, "").replace(/\n$/, ""))}</code></pre>`;
    return part.split(/\n\s*\n/).map((p) => p.trim()).filter(Boolean).map((p) => `<p>${inline(p)}</p>`).join("");
  }).join("");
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
  data = await api("/api/answer", { id: q.id, correct, response });
  render();
}

// ---------- chrome ----------
function renderChrome() {
  document.getElementById("date").textContent = new Date(data.date + "T12:00:00").toLocaleDateString(undefined, { weekday: "long", month: "short", day: "numeric" });
  const s = data.stats.streak;
  document.getElementById("streak").textContent = s ? `🔥 ${s}-day streak` : "";
  document.getElementById("dots").innerHTML = data.questions.map((q, i) => {
    const r = data.results[q.id];
    return `<div class="dot ${r ? (r.correct ? "ok" : "bad") : i === idx ? "now" : ""}"></div>`;
  }).join("");
}

const verdict = (ok) => `<div class="banner ${ok ? "ok" : "bad"}">${ok ? "Correct" : "Not quite"}</div>`;
const explain = (q) => `<div class="explain"><div class="label">Explanation</div>${fmt(q.explanation)}</div>`;
const nextBtn = () => `<div class="actions"><button class="primary" id="next">${idx === data.questions.length - 1 ? "See results" : "Next question"} →</button></div><div class="kbd">Press Enter to continue</div>`;

function head(q, n) {
  return `<div class="tags"><span>Question ${n} of ${data.questions.length}</span><span class="tag type">${TYPE_LABEL[q.type]}</span><span class="tag">${esc(q.topic)}</span></div>`;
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
  else idx = data.questions.length; // summary
  render();
}

function renderSummary() {
  const qs = data.questions;
  const right = qs.filter((q) => data.results[q.id].correct).length;
  const s = data.stats;
  const acc = s.answered ? Math.round((100 * s.correct) / s.answered) : 0;
  const msg = right === qs.length ? "Perfect day." : right >= 3 ? "Solid work." : "Tough day, and those are the most useful ones. Missed questions come back tomorrow.";
  const rows = qs.map((q) => {
    const ok = data.results[q.id].correct;
    const title = q.type === "flashcard" ? q.front : q.code ? `${q.prompt} (${q.code.split("\n")[0].trim()})` : q.prompt;
    return `<li><span class="mark ${ok ? "ok" : "bad"}">${ok ? "✓" : "✗"}</span><span>${inline(title.length > 90 ? title.slice(0, 90) + "…" : title)}</span><span class="t">${esc(q.topic)}</span></li>`;
  }).join("");
  const weak = s.topics.filter((t) => t.seen >= 2).slice(0, 3).map((t) => `${esc(t.topic)} (${t.correct}/${t.seen})`).join(", ");
  app.innerHTML = `<div class="card">
    <div class="tags"><span>Today's results</span></div>
    <div class="score">${right} / ${qs.length}</div><p>${msg}</p>
    <ul class="review">${rows}</ul>
    <div class="stats">
      <div class="stat"><b>${s.streak}</b><span>day streak</span></div>
      <div class="stat"><b>${acc}%</b><span>lifetime accuracy</span></div>
      <div class="stat"><b>${s.mastered}</b><span>questions mastered</span></div>
      <div class="stat"><b>${s.questions_seen}/${s.bank_size}</b><span>questions seen</span></div>
    </div>
    ${weak ? `<p class="hint">Weakest topics so far: ${weak}</p>` : ""}
    <div class="actions"><button class="ghost" id="review">Review today's explanations</button></div>
    <p class="hint">See you tomorrow at ${fmtTime(data.time)}.</p></div>`;
  document.getElementById("review").addEventListener("click", () => { idx = 0; render(); });
}

function render() {
  renderChrome();
  if (idx >= data.questions.length) return renderSummary();
  renderQuestion();
}

document.addEventListener("keydown", (e) => {
  if (!data || idx >= data.questions.length || e.metaKey || e.ctrlKey || e.altKey) return;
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
    const firstOpen = data.questions.findIndex((q) => !data.results[q.id]);
    idx = firstOpen === -1 ? data.questions.length : firstOpen;
    render();
  } catch (err) {
    app.innerHTML = `<div class="card"><h2>Couldn't load today's questions</h2><p>${esc(err.message)}</p></div>`;
  }
})();
