# Rebuild the six project pages from the text files in _edit/text/.
# Run from the repo root:   python3 _edit/preview.py
# Only projects/*.html are rewritten. To undo:   git checkout projects/
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build
os.makedirs(os.path.join(ROOT, "projects"), exist_ok=True)
for i, p in enumerate(build.PROJECTS):
    with open(os.path.join(ROOT, "projects", p["slug"] + ".html"), "w") as f:
        f.write(build.project(i))
print("updated", len(build.PROJECTS), "project pages from _edit/text/")
