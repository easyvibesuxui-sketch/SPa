"""Build the self-contained preview of NAMI.

    python3 build_artifact.py

Reads the repository and writes nami.html at its root: one file,
no local network dependencies. CSS and JS are inlined; every photograph, the
120 background stills, the 64 route stills and the marks go in as data URIs.
Google Fonts stays as an @import — the artifact host allows that origin.

Gotcha worth keeping: write the image arrays with json.dumps(), never repr().
repr() emits single-quoted strings that nest badly inside the inline script and
kill it silently — the only symptom is a preloader that never leaves.
"""
import base64, json, mimetypes, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT  = ROOT / 'nami.html'          # gitignored — a build output, not a source


def data_uri(rel):
    p = ROOT / rel
    mime = mimetypes.guess_type(p.name)[0] or 'application/octet-stream'
    if p.suffix == '.webp':
        mime = 'image/webp'
    return 'data:%s;base64,%s' % (mime, base64.b64encode(p.read_bytes()).decode())


def main():
    html = (ROOT / 'index.html').read_text()
    css  = (ROOT / 'assets/css/style.css').read_text()
    js   = (ROOT / 'assets/js/main.js').read_text()

    # photographs and marks, referenced from both the markup and the script
    for p in sorted((ROOT / 'assets/img/photos').glob('*.jpg')) + \
             [ROOT / 'assets/img/logo.svg', ROOT / 'assets/img/favicon.svg']:
        rel = str(p.relative_to(ROOT))
        uri = data_uri(rel)
        html = html.replace(rel, uri)
        js = js.replace(rel, uri)

    # the two frame sets: swap the path builders for array lookups
    steam = [data_uri('assets/img/steam/s-%03d.webp' % i) for i in range(120)]
    route = [data_uri('assets/img/route/r-%03d.webp' % i) for i in range(64)]
    js = re.sub(r"function fSrc\(i\) \{[^}]*\}", "function fSrc(i) { return STEAM[i]; }", js)
    js = re.sub(r"function rSrc\(i\) \{[^}]*\}", "function rSrc(i) { return ROUTE[i]; }", js)
    js = ('var STEAM = %s;\nvar ROUTE = %s;\n' % (json.dumps(steam), json.dumps(route))) + js

    # strip the document shell — the artifact host supplies it
    body = html[html.index('<body>') + len('<body>'):html.index('</body>')]
    body = body.replace('<script src="assets/js/main.js"></script>', '')

    # the artifact host allows fonts.googleapis.com, so the type survives
    fonts = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
             '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
             '<link href="https://fonts.googleapis.com/css2?'
             'family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400'
             '&family=Inter:wght@300;400;500'
             '&family=Noto+Serif+Georgian:wght@300;400&display=swap" rel="stylesheet">\n')

    # the title is the artifact's name and must not drift between republishes
    out = ('<title>NAMI Bathhouse</title>\n' + fonts +
           '<style>\n' + css + '\n</style>\n'
           "<script>document.documentElement.classList.remove('no-js');"
           "document.documentElement.classList.add('js');</script>\n"
           + body +
           '\n<script>\n' + js + '\n</script>\n')

    OUT.write_text(out)
    print('%s — %.1f MB' % (OUT, OUT.stat().st_size / 1024 / 1024))


if __name__ == '__main__':
    main()
