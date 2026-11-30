"""Compone il sito nella cartella docs/ (quella che GitHub Pages pubblica).

Uso, dalla cartella principale del progetto:   python src/build.py

Sorgenti (si modificano solo questi):
  src/<lingua>/_layout.html    scheletro della pagina (head, header, main, contatti)
  src/<lingua>/_header.html    menu; data-nav="<pagina>" marca la voce della pagina aperta
  src/<lingua>/_contatti.html  blocco contatti e footer
  src/<lingua>/<pagina>.html   contenuto: le prime due righe sono <!--title: ...--> e <!--desc: ...-->
  src/shared/_articoli.html, _atti.html   elenchi delle pubblicazioni (uguali nelle due lingue)
  src/style.css, src/pause.js  copiati in docs/assets/

Già pronti in docs/ (non generati): assets/kit/ (stili e script di base),
assets/ritratto.webp, index.html (rimanda a it/), favicon.svg, share.jpg, .nojekyll.
"""
import re
import shutil
from pathlib import Path

SRC = Path(__file__).resolve().parent
OUT = SRC.parent / "docs"
PAGES = {
    "it": ["index", "metodi", "progetti", "pubblicazioni", "chi-sono"],
    "en": ["index", "methods", "projects", "publications", "about"],
}
OTHER = {"it": "en", "en": "it"}


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def check(text: str, where: str) -> None:
    if "—" in text:
        raise SystemExit(f"{where}: trovato il trattino lungo, da rimuovere")
    if "{{" in text:
        raise SystemExit(f"{where}: segnaposto di build non sostituito")


shared = {
    "ARTICOLI": read(SRC / "shared" / "_articoli.html"),
    "ATTI": read(SRC / "shared" / "_atti.html"),
}

for lang, pages in PAGES.items():
    layout = read(SRC / lang / "_layout.html")
    header = read(SRC / lang / "_header.html")
    contacts = read(SRC / lang / "_contatti.html")
    out_dir = OUT / lang
    out_dir.mkdir(parents=True, exist_ok=True)
    for i, name in enumerate(pages):
        body = read(SRC / lang / f"{name}.html")
        m = re.match(r"\s*<!--\s*title:(.*?)-->\s*<!--\s*desc:(.*?)-->", body, re.S)
        if not m:
            raise SystemExit(f"{lang}/{name}.html: mancano le righe title/desc")
        title, desc = m.group(1).strip(), m.group(2).strip()
        body = body[m.end():]
        other = OTHER[lang]
        alt = f"../{other}/{PAGES[other][i]}.html"
        href = {lang: f"../{lang}/{name}.html", other: alt}
        h = header.replace(f'data-nav="{name}"', f'data-nav="{name}" aria-current="page"')
        page = (layout
                .replace("<!--HEADER-->", h)
                .replace("<!--BODY-->", body)
                .replace("<!--CONTATTI-->", contacts)
                .replace("{{TITLE}}", title)
                .replace("{{DESC}}", desc)
                .replace("{{ALT}}", alt)
                .replace("{{HREF_IT}}", href["it"])
                .replace("{{HREF_EN}}", href["en"]))
        for key, val in shared.items():
            page = page.replace(f"<!--{key}-->", val)
        check(page, f"{lang}/{name}")
        (out_dir / f"{name}.html").write_text(page, encoding="utf-8")
        print(f"docs/{lang}/{name}.html  {len(page.encode('utf-8')) // 1024} KB")

assets = OUT / "assets"
assets.mkdir(parents=True, exist_ok=True)
for f in ("style.css", "pause.js"):
    txt = read(SRC / f)
    check(txt, f)
    shutil.copyfile(SRC / f, assets / f)
print("docs/assets/style.css e pause.js aggiornati")
