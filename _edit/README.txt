Edit your project page text in the Codespace

1. Open a file in _edit/text/ (one per project) and change the words under each [tag].
   Keep the [tag] lines; don't add or remove them. Lines starting with // are notes.
2. Rebuild the pages:            python3 _edit/preview.py
3. Preview:                      open port 8000 from the Ports tab (start it with: python3 -m http.server 8000)
4. Like it?  git add -A, commit, push, merge into main as usual.
   Don't like it?                git checkout projects/      (puts the pages back)
