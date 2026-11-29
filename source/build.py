# Génère ../index.html : parcours Java + parcours Python, chacun en FR / EN / DE
import copy, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as fr
import content_en as en
import content_de as de
import content_py as py_fr
import content_py_en as py_en
import content_py_de as py_de
from ui import UI, COURSES, COURSE_UI


def goals_html(goals):
    return "<ul class='goals'>" + "".join(f"<li>{g}</li>" for g in goals) + "</ul>"


def translate_lesson(l, tl, lang, where):
    """Applique la traduction tl (helpers i18n) à une leçon FR l (modifiée sur place)."""
    l["title"] = tl["title"]
    where = f"{where} / {tl['title']}"
    assert len(l["slides"]) == len(tl["slides"]), f"{where}: slide count {len(l['slides'])} != {len(tl['slides'])}"
    for i, (s, ts) in enumerate(zip(l["slides"], tl["slides"])):
        ty = s["type"]
        if ty == "text":
            if "goals" in ts:
                s["title"], s["html"] = UI[lang]["goals"], goals_html(ts["goals"])
            else:
                assert "h" in ts, f"{where} #{i}: expected TX"
                s["title"], s["html"] = ts["t"], ts["h"]
        elif ty == "code":
            assert set(ts) == {"t", "n"}, f"{where} #{i}: expected CO"
            if s["note"] and not ts["n"]:
                print(f"WARN missing note {where} #{i}")
            s["title"], s["note"] = ts["t"], ts["n"]
        elif ty == "quiz":
            assert "q" in ts and len(ts["o"]) == len(s["options"]), f"{where} #{i}: expected QU"
            s["question"], s["options"], s["explain"] = ts["q"], ts["o"], ts["x"]
            s["title"] = UI[lang]["quiz"]
        elif ty == "exercise":
            assert "k" in ts, f"{where} #{i}: expected EX"
            s["title"], s["task"] = ts["t"], ts["k"]
            if ts["s"]:
                s["solution"] = ts["s"].strip("\n")


def translate(base, tr, lang):
    mods = copy.deepcopy(base)
    assert len(mods) == len(tr), f"{lang}: module count"
    for m, tm in zip(mods, tr):
        for k in ("weeks", "title", "summary", "deliverable"):
            m[k] = tm[k]
        assert len(m["lessons"]) == len(tm["lessons"]), f"{lang}: lessons in {m['id']}"
        for l, tl in zip(m["lessons"], tm["lessons"]):
            translate_lesson(l, tl, lang, f"{lang} / {m['id']}")
    return mods


# ------------------------------------------------------------------ parcours Java
java = {
    "fr": {"modules": fr.MODULES, "project": fr.PROJECT},
    "en": {"modules": translate(fr.MODULES, en.MODULES, "en"), "project": en.PROJECT},
    "de": {"modules": translate(fr.MODULES, de.MODULES, "de"), "project": de.PROJECT},
}

# ------------------------------------------------------------------ parcours Python
TEXT_KEYS = ("title", "html", "note", "question", "explain", "task")


def reuse_lesson(spec, java_modules, subs, used):
    """Copie une leçon du parcours Java (déjà traduite) et l'adapte au parcours Python."""
    mid, li = spec["reuse"]
    jm = next(m for m in java_modules if m["id"] == mid)
    l = copy.deepcopy(jm["lessons"][li])
    for i, code in spec["code"].items():
        assert l["slides"][i]["type"] == "code", f"reuse {mid}/{li} #{i}: not a code slide"
        l["slides"][i]["code"] = code.strip("\n")
    for old, new in spec["code_sub"]:
        hits = [s for s in l["slides"] if s["type"] == "code" and old in s["code"]]
        assert hits, f"reuse {mid}/{li}: code_sub not found: {old!r}"
        for s in hits:
            s["code"] = s["code"].replace(old, new)
    for old, new in subs:
        for s in [l] + l["slides"]:
            for k in TEXT_KEYS:
                if isinstance(s.get(k), str) and old in s[k]:
                    s[k] = s[k].replace(old, new); used.add(old)
            if "options" in s:
                for j, o in enumerate(s["options"]):
                    if old in o:
                        s["options"][j] = o.replace(old, new); used.add(old)
    return l


def build_python(lang, tr_modules, subs):
    used = set()
    mods = copy.deepcopy(py_fr.MODULES)
    if tr_modules is not None:
        assert len(mods) == len(tr_modules), f"py {lang}: module count"
    for mi, m in enumerate(mods):
        tm = tr_modules[mi] if tr_modules is not None else None
        if tm:
            for k in ("weeks", "title", "summary", "deliverable"):
                m[k] = tm[k]
            assert len(m["lessons"]) == len(tm["lessons"]), f"py {lang}: lessons in {m['id']}"
        for li, l in enumerate(m["lessons"]):
            if "reuse" in l:
                assert tm is None or tm["lessons"][li] == "REUSE", f"py {lang} {m['id']}/{li}: expected REUSE"
                m["lessons"][li] = reuse_lesson(l, java[lang]["modules"], subs, used)
            elif tm is not None:
                assert tm["lessons"][li] != "REUSE", f"py {lang} {m['id']}/{li}: unexpected REUSE"
                translate_lesson(l, tm["lessons"][li], lang, f"py {lang} / {m['id']}")
    unused = [o for o, _ in subs if o not in used]
    assert not unused, f"py {lang}: SUBS not applied: {unused}"
    return mods


python = {
    "fr": {"modules": build_python("fr", None, py_fr.SUBS), "project": py_fr.PROJECT},
    "en": {"modules": build_python("en", py_en.MODULES, py_en.SUBS), "project": py_en.PROJECT},
    "de": {"modules": build_python("de", py_de.MODULES, py_de.SUBS), "project": py_de.PROJECT},
}

# Garde-fou : plus aucune mention de la stack Java dans les leçons reprises
for lang, c in python.items():
    for m in c["modules"]:
        for l in m["lessons"]:
            blob = json.dumps(l, ensure_ascii=False).replace("PostgreSQL, MySQL, SQLite", "")
            for word in ("Spring", "MySQL", "Maven", "8080", "Main.java"):
                assert word not in blob or "parcours Java" in blob or "Java track" in blob or "Java-Kurs" in blob, \
                    f"py {lang} / {m['id']} / {l['title']}: mentions {word}"

course = {"java": java, "python": python}

here = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(here, "template.html"), encoding="utf-8").read()
js = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
out = (t.replace("__DATA__", js(course)).replace("__UI__", js(UI))
        .replace("__COURSES__", js(COURSES)).replace("__COURSE_UI__", js(COURSE_UI)))
open(os.path.join(here, "..", "index.html"), "w", encoding="utf-8").write(out)
for cid, c in course.items():
    n = sum(len(l["slides"]) for m in c["fr"]["modules"] for l in m["lessons"])
    nl = sum(len(m["lessons"]) for m in c["fr"]["modules"])
    print(f"{cid}: {len(c['fr']['modules'])} modules, {nl} lessons, {n} slides per language")
print("languages", list(java), "bytes", len(out))
