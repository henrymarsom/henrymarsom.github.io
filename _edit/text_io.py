# Export every project page's words to plain text files, and read edited files back.
# The [tags] in the files say where each piece of text goes; the build applies text/*.json on top of the page data.
import os, re, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
TEXT_DIR = os.path.join(HERE, "text")

ENT = {"&deg;": "°", "&micro;": "µ", "&times;": "×", "&minus;": "−", "&ndash;": "–", "&mdash;": "—",
       "&rarr;": "→", "&larr;": "←", "&Omega;": "Ω", "&plusmn;": "±", "&asymp;": "≈", "&le;": "≤", "&ge;": "≥",
       "&nbsp;": " ", "&amp;": "&"}
NBSP = "\u00a0"

def to_plain(s):
    for k, v in ENT.items():
        s = s.replace(k, NBSP if k == "&nbsp;" else v)
    return s.replace(NBSP, " ")  # non-breaking spaces are put back on import where they were

def walk(p):
    """Yield (tag, path, note) for every editable string, in page order."""
    yield "title", ("title",), ""
    yield "dek", ("dek",), "the one-sentence summary under the title"
    for i, _ in enumerate(p.get("stats") or []):
        yield f"stat {i+1} number", ("stats", i, 0), ""
        yield f"stat {i+1} label", ("stats", i, 1), ""
    for si, sec in enumerate(p["sections"]):
        S = f"s{si+1}"
        yield f"{S} heading", ("sections", si, 1), ""
        for bi, b in enumerate(sec[2]):
            B = f"{S}.{bi+1}"
            base = ("sections", si, 2, bi)
            k = b[0]
            if k in ("p", "todo"):
                yield f"{B} paragraph", base + (1,), ""
            elif k == "eq":
                yield f"{B} equation", base + (1,), "math, written in LaTeX"
            elif k in ("fig", "wide"):
                yield f"{B} caption", base + (2,), "picture caption"
            elif k == "pair":
                yield f"{B} left caption", base + (1, 1), "picture caption"
                yield f"{B} right caption", base + (2, 1), "picture caption"
            elif k == "list":
                for j, _ in enumerate(b[1]):
                    yield f"{B} list item {j+1}", base + (1, j), ""
            elif k == "specs":
                for j, _ in enumerate(b[1]):
                    yield f"{B} spec {j+1} label", base + (1, j, 0), ""
                    yield f"{B} spec {j+1} value", base + (1, j, 1), ""
            elif k == "table":
                for j, _ in enumerate(b[1]):
                    yield f"{B} table header {j+1}", base + (1, j), ""
                for r, row in enumerate(b[2]):
                    for c, _ in enumerate(row):
                        yield f"{B} table row {r+1} col {c+1}", base + (2, r, c), ""
                if len(b) > 3 and b[3]:
                    yield f"{B} table caption", base + (3,), ""
            elif k == "callouts":
                for j, _ in enumerate(b[4]):
                    yield f"{B} label {j+1}", base + (4, j, 5), "numbered label on the drawing"
                yield f"{B} caption", base + (5,), "picture caption"
            elif k == "gallery":
                for j, _ in enumerate(b[1]):
                    yield f"{B} drawing {j+1} caption", base + (1, j, 1), ""
                if len(b) > 2 and b[2]:
                    yield f"{B} gallery caption", base + (2,), ""
            elif k == "svgfig":
                yield f"{B} caption", base + (2,), "picture caption"

def get(obj, path):
    for k in path:
        obj = obj[k]
    return obj

def _set(obj, path, value):
    # page data is made of tuples, so rebuild each level on the way back up
    if len(path) == 1:
        if isinstance(obj, tuple):
            l = list(obj); l[path[0]] = value; return tuple(l)
        obj[path[0]] = value; return obj
    child = _set(obj[path[0]], path[1:], value)
    if isinstance(obj, tuple):
        l = list(obj); l[path[0]] = child; return tuple(l)
    obj[path[0]] = child; return obj

def export(projects):
    os.makedirs(TEXT_DIR, exist_ok=True)
    for p in projects:
        out = [f"// {p['title']}: every piece of text on this project page.",
               "// Change the words under each [tag]. Keep the [tags] as they are, and don't add or remove any.",
               "// A blank line between tags is fine. Equations are LaTeX: leave them unless you know LaTeX.", ""]
        for tag, path, note in walk(p):
            out.append(f"[{tag}]" + (f"   // {note}" if note else ""))
            out.append(to_plain(str(get(p, path))))
            out.append("")
        open(os.path.join(TEXT_DIR, p["slug"] + ".txt"), "w", encoding="utf-8").write("\n".join(out))

def parse(txt):
    vals, cur, buf = {}, None, []
    for line in txt.splitlines():
        m = re.match(r"^\[(.+?)\]\s*(//.*)?$", line.strip())
        if m:
            if cur is not None:
                vals[cur] = "\n".join(buf).strip()
            cur, buf = m.group(1).strip(), []
        elif cur is not None and not line.strip().startswith("//"):
            buf.append(line)
    if cur is not None:
        vals[cur] = "\n".join(buf).strip()
    return vals

def apply(projects):
    """Put edited text from text/<slug>.txt back into the page data before building.
    A tag that's been deleted from the file removes that piece from the page: a paragraph,
    caption, list item, or a whole picture or table if all of its tags are gone."""
    out = []
    for p in projects:
        f = os.path.join(TEXT_DIR, p["slug"] + ".txt")
        if not os.path.exists(f):
            out.append(p); continue
        vals = parse(open(f, encoding="utf-8").read())
        tags = list(walk(p))
        for tag, path, _ in tags:
            if tag in vals and to_plain(str(get(p, path))) != vals[tag]:
                p = _set(p, path, html.escape(vals[tag], quote=False) if "<" not in vals[tag] else vals[tag])
        missing = {path for tag, path, _ in tags if tag not in vals and tag not in ("title",)}
        if missing:
            p = dict(p)
            secs = []
            for si, sec in enumerate(p["sections"]):
                blocks = []
                for bi, b in enumerate(sec[2]):
                    base = ("sections", si, 2, bi)
                    mine = [path for _, path, _ in tags if path[:4] == base]
                    if mine and all(m in missing for m in mine):
                        continue                      # whole block deleted
                    if b[0] == "list":
                        items = [it for j, it in enumerate(b[1]) if base + (1, j) not in missing]
                        b = (b[0], items) + tuple(b[2:])
                    blocks.append(b)
                if not blocks and ("sections", si, 1) in missing:
                    continue                          # whole section deleted
                secs.append((sec[0], sec[1], blocks) + tuple(sec[3:]))
            p["sections"] = secs
        out.append(p)
    return out
