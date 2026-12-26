"""Build the Vietnamese (index.html, default) and Korean (ko/index.html) pages
from src/page.html. Text is written as [[Korean||Vietnamese]].
Run: python3 build.py"""
import re, pathlib
root = pathlib.Path(__file__).parent
src = (root / "src/page.html").read_text(encoding="utf-8")
css = (root / "src/base.css").read_text(encoding="utf-8") + "\n" + (root / "src/extra.css").read_text(encoding="utf-8")
pat = re.compile(r"\[\[(.*?)\|\|(.*?)\]\]", re.S)
for lang, prefix, out in [("vi", "", "index.html"), ("ko", "../", "ko/index.html")]:
    html = pat.sub(lambda m: m.group(1) if lang == "ko" else m.group(2), src)
    assert "[[" not in html and "]]" not in html, "unbalanced marker"
    html = html.replace("{CSS}", css).replace('href="{R}"', 'href="%s"' % (prefix or "./")).replace("{R}", prefix)
    p = root / out
    p.parent.mkdir(exist_ok=True)
    p.write_text(html, encoding="utf-8")
    print("wrote", out, len(html))
