"""Lessons: the wiki in lessons/, its study order, and the Understand Anything graph.

lessons/index.md sets the order (one topic per workday). Each lesson's frontmatter
lists the bank questions that check it and which lessons it builds on. The graph in
lessons/.ua/ (built with /understand-knowledge) adds each lesson's key ideas.
"""
import re

from . import config

LESSONS_DIR = config.ROOT / "lessons"
EXPLAIN_COMMAND = "/understand-anything:understand-explain article:%s"

_FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
_WIKILINK = re.compile(r"\[\[([a-z0-9-]+)(?:\|[^\]]+)?\]\]")


def _order():
    """[(slug, module)] in index.md order."""
    module, out = "", []
    for line in (LESSONS_DIR / "index.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            module = line[3:].strip()
        else:
            out.extend((slug, module) for slug in _WIKILINK.findall(line))
    return out


def _parse(slug, module):
    text = (LESSONS_DIR / (slug + ".md")).read_text(encoding="utf-8")
    meta = {}
    front = _FRONTMATTER.match(text)
    if front:
        for line in front.group(1).splitlines():
            key, _, value = line.partition(":")
            meta[key.strip()] = [v.strip() for v in value.split(",") if v.strip()]
        text = text[front.end():]
    title, _, body = text.strip().partition("\n")
    return {"slug": slug, "module": module, "title": title.lstrip("# ").strip(), "body": body.strip(),
            "questions": meta.get("questions", []), "builds_on": meta.get("builds_on", [])}


def all_lessons():
    """{slug: lesson}, in study order. Read fresh so edits show up without a restart."""
    return {slug: _parse(slug, module) for slug, module in _order()}


def key_ideas(slug, limit=3):
    """Claims the graph attaches to a lesson. Empty if the graph hasn't been built."""
    graph = config.read_json(LESSONS_DIR / ".ua" / "knowledge-graph.json", {})
    nodes = {n["id"]: n for n in graph.get("nodes", [])}
    ideas = []
    for edge in graph.get("edges", []):
        node = nodes.get(edge["target"])
        if edge["source"] == "article:" + slug and node and node["type"] == "claim":
            ideas.append(node["summary"])
    return ideas[:limit]


def concept_map(slug, lessons):
    ref = lambda s: {"slug": s, "title": lessons[s]["title"]}
    lesson = lessons[slug]
    before = [s for s in lesson["builds_on"] if s in lessons]
    after = [s for s, other in lessons.items() if slug in other["builds_on"]]
    related = [s for s in dict.fromkeys(_WIKILINK.findall(lesson["body"]))
               if s in lessons and s != slug and s not in before and s not in after]
    return {"builds_on": [ref(s) for s in before], "leads_to": [ref(s) for s in after],
            "related": [ref(s) for s in related], "ideas": key_ideas(slug)}


def payload(slug, lessons=None):
    """Everything the browser needs to show one lesson."""
    lessons = lessons or all_lessons()
    lesson = lessons[slug]
    return {"slug": slug, "title": lesson["title"], "module": lesson["module"], "body": lesson["body"],
            "number": list(lessons).index(slug) + 1, "total": len(lessons),
            "map": concept_map(slug, lessons), "command": EXPLAIN_COMMAND % slug}
