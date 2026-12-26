#!/usr/bin/env python3
"""Survey every context-v/ folder in scope: one command, one folder of results.

  python3 survey.py [PATH] [--scope repo|tree|lineage] [--repos a,b] [--out DIR] [...]

Runs scan.py, then writes SURVEY.md (for agents) and three linked pages (for people):
survey-board.html, survey-ledger.html and survey-map.html. Takes every scan.py flag.

Results go to context-v/extra/survey/ in the repo at PATH. That folder gets its own
.gitignore, so a survey can't be committed by accident even where extra/ isn't ignored.
Reads docs and never edits them. Standard library only.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import report  # noqa: E402
import scan  # noqa: E402
import spike_board  # noqa: E402
import spike_ledger  # noqa: E402
import spike_map  # noqa: E402

VIEWS = [("board", "Board", spike_board), ("ledger", "Ledger", spike_ledger), ("map", "Map", spike_map)]

NAV_CSS = """<style>
.views{display:flex;gap:4px;font:500 13px/1 var(--font__display,system-ui)}
.views a{padding:8px 12px;border:1px solid var(--color-border);border-radius:4px;
  color:var(--color-text-dim);text-decoration:none}
.views a:hover,.views a:focus-visible{color:var(--color-accent);border-color:var(--color-accent)}
.views a[aria-current]{color:var(--color-text);border-color:var(--color-accent)}
</style>
</head>"""

# Carry the chosen repo and color mode across: pages opened from disk may not share storage.
NAV_JS = """<script>
document.querySelector('.views').addEventListener('click',function(e){
  var a=e.target.closest('a');if(!a)return;
  var h=['mode='+document.documentElement.getAttribute('data-mode')];
  var s=window.cvScope&&cvScope.get();if(s)h.unshift('scope='+encodeURIComponent(s));
  a.hash=h.join('&');
});
</script>
</body>"""


def link_views(out, current):
    """Add Board / Ledger / Map links to a page's header, beside its color-mode buttons."""
    path = os.path.join(out, f"survey-{current}.html")
    with open(path, encoding="utf-8") as f:
        page = f.read()
    links = "".join(
        f'<a href="survey-{key}.html"{" aria-current=" + chr(34) + "page" + chr(34) if key == current else ""}>{label}</a>'
        for key, label, _ in VIEWS)
    page = page.replace("</head>", NAV_CSS, 1)
    page = page.replace('<div class="modes"', f'<nav class="views" aria-label="Survey views">{links}</nav>\n<div class="modes"', 1)
    head, _, tail = page.rpartition("</body>")
    with open(path, "w", encoding="utf-8") as f:
        f.write(head + NAV_JS + tail)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return scan.main(["--help"])
    args = scan.parser().parse_args(argv)
    out = args.out
    if not out:
        root = scan.nearest_repo(args.path) or os.path.abspath(args.path)
        out = os.path.join(root, "context-v", "extra", "survey")
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, ".gitignore"), "w", encoding="utf-8") as f:
            f.write("*\n")
        argv += ["--out", out]
    code = scan.main(argv)
    if code:
        return code
    data = os.path.join(out, "survey.json")
    report.main([data])
    for key, _, view in VIEWS:
        view.main([data])
        link_views(out, key)
    print(f"read:  {os.path.abspath(os.path.join(out, 'SURVEY.md'))}")
    print(f"open:  {os.path.abspath(os.path.join(out, 'survey-board.html'))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
