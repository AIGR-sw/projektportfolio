"""Build the GitHub Pages /docs directory. Requires Python 3.8+."""
import json
import re
import shutil
import tempfile
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def field(data, key):
    value = data[key]
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Text fehlt: {key}")
    return escape(value.strip(), quote=True)

def asset(source, name, dest, suffixes):
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", name) or Path(name).suffix not in suffixes:
        raise ValueError(f"Ungültiger Medienname: {name}")
    path = source / name
    if path.resolve().parent != source.resolve() or path.is_symlink():
        raise ValueError(f"Ungültiger Medienpfad: {path}")
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(path, dest / name)
    return name

IMAGES = {".jpg", ".jpeg", ".png", ".webp", ".gif"}

def figure(item, folder, out):
    dest = out / "media" / folder.name
    prefix = f"media/{folder.name}/"
    alt = field(item, "alt")
    caption = field(item, "caption")
    if item["type"] == "video":
        src = prefix + asset(folder/"media", item["file"], dest, {".mp4", ".webm"})
        poster = prefix + asset(folder/"media", item["poster"], dest, IMAGES)
        visual = f'<video controls playsinline preload="none" poster="{poster}" aria-label="{alt}" src="{src}"><a href="{src}">Video öffnen</a></video>'
    elif item["type"] == "image":
        src = prefix + asset(folder/"media", item["file"], dest, IMAGES)
        visual = f'<img loading="lazy" src="{src}" alt="{alt}">'
    else:
        raise ValueError("Unbekannter Medientyp")
    return f'<figure>{visual}<figcaption>{caption}</figcaption></figure>'

def build(out):
    profile = read(ROOT/"profile.json")
    projects = [(p.parent, read(p)) for p in (ROOT/"projects").glob("*/project.json")]
    entries, articles = [], []
    hero = ""
    for folder, data in sorted(projects, key=lambda pair: (pair[1]["order"], pair[0].name)):
        slug = folder.name
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or slug in {"oben","inhalt","projekte"}:
            raise ValueError(f"Ungültiger Slug: {slug}")
        title = field(data,"title")
        entries.append(f'<a href="#{slug}">{title}</a>')
        if type(data["example"]) is not bool:
            raise ValueError("example muss true oder false sein")
        sample = "Fiktives Beispiel" if data["example"] else ""
        figures = "".join(figure(m,folder,out) for m in data["media"])
        details = "".join(f'<dt>{label}</dt><dd>{field(data,key)}</dd>' for key,label in
                          [("task","Aufgabe"),("contribution","Zur Illustration" if sample else "Mein Beitrag"),("result","Ergebnis")])
        links = []
        for link in data["links"]:
            url = urlsplit(link["url"])
            if url.scheme != "https" or not url.hostname:
                raise ValueError("Quelle braucht eine öffentliche HTTPS-Adresse")
            links.append(f'<a href="{field(link,"url")}">{field(link,"label")}</a>')
        gallery = f'<div>{figures}</div>' if figures else ""
        sample_label = f'<p class="category">{sample}</p>' if sample else ""
        partner = f'<p class="partner">{field(data,"partner")}</p>' if "partner" in data else ""
        articles.append(f'<article class="project" id="{slug}">{sample_label}{partner}<h3>{title}</h3><div class="body">{gallery}<div><dl>{details}</dl><div class="sources">{"".join(links)}</div></div></div></article>')
    if profile["portrait"]:
        portrait = asset(ROOT,profile["portrait"],out/"media"/"profil",IMAGES)
        hero = f'<figure class="portrait"><img src="media/profil/{portrait}" alt="{field(profile,"portrait_alt")}"></figure>'
    index = "".join(f"<li>{entry}</li>" for entry in entries)
    contact = []
    for link in profile.get("contact", []):
        url = urlsplit(link["url"])
        if not (url.scheme == "mailto" or (url.scheme == "https" and url.hostname)):
            raise ValueError("Kontakt braucht eine HTTPS- oder mailto-Adresse")
        contact.append(f'<a href="{field(link,"url")}">{field(link,"label")}</a>')
    name = field(profile,"name")
    heading = field(profile,"headline")
    html = f'''<!doctype html>
<html lang="de-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} · {heading}</title><link rel="stylesheet" href="style.css"></head>
<body id="oben"><a class="skip" href="#inhalt">Zum Inhalt</a>
<header><a class="brand" href="#oben">{name}</a><span class="credentials">{field(profile,"credentials")}</span></header>
<main id="inhalt"><section class="hero"><h1>{heading}</h1><div class="intro">{hero}<p>{field(profile,"intro")}</p></div></section>
<nav class="index" id="projekte" aria-label="Projektübersicht"><h2>Projekte</h2><ul class="project-links">{index}</ul></nav>
{"".join(articles)}</main><footer><div class="about"><strong>{name}</strong></div><nav class="footer-links" aria-label="Kontakt">{"".join(contact)}<a href="#oben">Nach oben ↑</a></nav></footer></body></html>'''
    (out/"index.html").write_text(html,encoding="utf-8")
    shutil.copyfile(ROOT/"style.css",out/"style.css")
    (out/".nojekyll").touch()

if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=ROOT) as temp:
        stage = Path(temp)/"docs"
        stage.mkdir()
        build(stage)
        docs = ROOT/"docs"
        if docs.exists():
            docs.rename(Path(temp)/"previous")
        stage.rename(docs)
    print("Fertig: docs/index.html")
