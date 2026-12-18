import re, sys, html, pathlib
src, out_dir = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
pages = [("privacy-policy.md", "privacy.html", "Privacy Policy",
          "Wondrly collects no data: no accounts, no ads, no analytics, no tracking. Everything stays on your child's device, or in your own iCloud if you turn on sync."),
         ("terms-of-use.md", "terms.html", "Terms of Use",
          "The rules for using Wondrly, a learning app for children aged 5 to 14.")]
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[(.+?)\]\((.+?)\)", lambda m: f'<a href="{m.group(2).replace("privacy-policy.md","privacy.html")}">{m.group(1)}</a>', t)
    return t
def head(title, desc, fname):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Wondrly</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#7A4BD6">
<link rel="stylesheet" href="styles.css">
<link rel="icon" type="image/png" sizes="32x32" href="assets/icon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="assets/icon-192.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
</head>
<body>
<main>
<nav class="top"><a class="brand" href="./"><img src="assets/icon-64.png" alt="" width="32" height="32">Wondrly</a><div class="links"><a href="support.html">Support</a><a href="privacy.html"{' aria-current="page"' if fname=="privacy.html" else ''}>Privacy</a><a href="terms.html"{' aria-current="page"' if fname=="terms.html" else ''}>Terms</a></div></nav>
'''
FOOT = '<footer><a href="support.html">Support</a> · <a href="privacy.html">Privacy Policy</a> · <a href="terms.html">Terms of Use</a> · <a href="./">Wondrly</a></footer>\n</main>\n</body>\n</html>\n'
for md, fname, title, desc in pages:
    lines = (src / md).read_text().splitlines()
    body, in_sec, in_ul, intro_done = [], False, False, False
    def close_ul():
        global in_ul
        if in_ul: body.append("</ul>"); in_ul = False
    for ln in lines:
        if ln.startswith("# "):
            body.append(f"<h1>{inline(ln[2:].replace('Wondrly ',''))}</h1>")
        elif ln.startswith("**Effective date"):
            body.append(f'<p class="updated">{inline(ln.strip("*"))}</p>')
        elif ln.startswith("## "):
            close_ul()
            if in_sec: body.append("</section>")
            body.append(f'<section class="card"><h2>{inline(ln[3:])}</h2>'); in_sec = True
        elif ln.startswith("- "):
            if not in_ul: body.append("<ul>"); in_ul = True
            body.append(f"<li>{inline(ln[2:])}</li>")
        elif ln.strip():
            close_ul()
            cls = ' class="intro"' if not in_sec else ''
            body.append(f"<p{cls}>{inline(ln)}</p>")
    close_ul()
    if in_sec: body.append("</section>")
    (out_dir / fname).write_text(head(title, desc, fname) + "\n".join(body) + "\n" + FOOT)
print("ok")
