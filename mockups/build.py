#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml"]
# ///
# ABOUTME: Renders the redesign mockups into mockups/_out from the built Jekyll site and projects.yml.
# ABOUTME: Each direction gets a home page, the Kafka compaction post, and the projects page.
import html
import re
import shutil
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "mockups" / "_out"
SITE = ROOT / "docs" / "_site"
POST = SITE / "2023/07/30/understanding-kafka-compaction.html"
POST_TITLE = "Understanding Kafka Compaction"
POST_DATE = date(2023, 7, 30)
INTRO = (
    "Notes on software engineering: Kafka, command line tooling, JVM performance, "
    "and whatever else turns out to be worth writing down."
)

DIRECTIONS = {
    "document": "Document",
    "code-forward": "Code-forward",
    "index-first": "Index-first",
    "index-a": "Index A: softer ink",
    "index-b": "Index B: sections replace the links",
    "index-c": "Index C: everything on the home page",
}

# how each index-first variation differs: its header links and its home page sections
VARIANTS = {
    "index-first": {"nav": ["Projects", "Presentations", "Contact"], "sections": ["writing", "projects"]},
    "index-a": {"nav": ["Projects", "Presentations", "Contact"], "sections": ["writing", "projects"]},
    "index-b": {"nav": ["Contact"], "sections": ["writing", "projects", "presentations"]},
    "index-c": {"nav": [], "sections": ["writing", "projects-full", "presentations", "contact"]},
}

PRESENTATIONS = [
    ("Decoupling Microservices with Kafka and Hollow", "https://tednaleid.github.io/decoupling-microservices/", "2017-07"),
    ("Intro to Elixir", "https://tednaleid.github.io/intro-to-elixir/", "2015-06"),
    ("Understanding Git", "https://tednaleid.github.io/understanding-git/", "2014-07"),
    ("Using Grails Asset Pipeline", "https://tednaleid.github.io/asset-pipeline-presentation/", "2014-07"),
    ("Functional Reactive Programming", "https://tednaleid.github.io/frp_presentation/#/", "2013-12"),
    ("Redis & Groovy & Grails", "https://www.slideshare.net/tednaleid/redis-and-groovy-and-grails-gr8conf-2011", "2011-07"),
    ("Distributed Version Control with Mercurial", "https://www.slideshare.net/tednaleid/mercurial-dvcs-presentation-to-devjam-1142009-2426116", "2009-11"),
    ("Grails build-test-data Plugin", "https://www.slideshare.net/tednaleid/grails-buildtestdata-plugin-1723277", "2009-07"),
]


def posts():
    found = []
    for path in sorted((ROOT / "docs" / "_posts").glob("*.markdown"), reverse=True):
        year, month, day = (int(part) for part in path.name.split("-")[:3])
        title = re.search(r'^title:\s*"?(.*?)"?\s*$', path.read_text(), re.M).group(1)
        found.append((date(year, month, day), title))
    return found


def post_body():
    text = POST.read_text()
    start = text.index('itemprop="articleBody">') + len('itemprop="articleBody">')
    end = text.index('</div><a class="u-url"')
    body = text[start:end]
    # a block that scrolls sideways has to be reachable from the keyboard
    return body.replace('<pre class="highlight">', '<pre class="highlight" tabindex="0">')


def contents(body):
    items = []
    for level, anchor, inner in re.findall(r'<h([234]) id="([^"]+)">(.*?)</h\1>', body, re.S):
        label = re.sub(r"<a [^>]*>#</a>", "", inner)
        label = " ".join(re.sub(r"<[^>]+>", "", label).split())
        items.append(f'<li class="level-{level}"><a href="#{anchor}">{label}</a></li>')
    return '<nav class="contents" aria-label="Contents"><h2>Contents</h2><ol>' + "".join(items) + "</ol></nav>"


# marks the contents link for the section being read; the only script on the site
CONTENTS_SCRIPT = """<script type="module">
const links = [...document.querySelectorAll('.contents a')];
const headings = links.map(link => document.getElementById(link.hash.slice(1)));
let active;
const sync = () => {
  const next = links[headings.findLastIndex(heading => heading.getBoundingClientRect().top < 120)];
  if (next === active) return;
  active?.removeAttribute('aria-current');
  next?.setAttribute('aria-current', 'true');
  next?.scrollIntoView({ block: 'nearest' });
  active = next;
};
addEventListener('scroll', () => requestAnimationFrame(sync), { passive: true });
sync();
</script>"""


def page(direction, name, title, main):
    others = " ".join(
        f'<a href="../{slug}/{name}.html">{label}</a>' for slug, label in DIRECTIONS.items()
    )
    variant = VARIANTS.get(direction, VARIANTS["index-first"])
    hrefs = {"Projects": "projects.html", "Presentations": "#", "Contact": "#"}
    links = "\n".join(f'<a href="{hrefs[label]}">{label}</a>' for label in variant["nav"])
    nav = f'<nav aria-label="Site">\n{links}\n</nav>' if links else ""
    footer = (
        ""
        if "contact" in variant["sections"]
        else '<footer class="site-footer">\n<a href="#">RSS feed</a>\n'
        '<a href="https://github.com/tednaleid">GitHub</a>\n</footer>'
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="../css/{direction}.css">
</head>
<body class="page-{name}">
<div class="page">
<header class="site-header">
<a class="site-title" href="home.html">Ted Naleid's Notes</a>
{nav}
</header>
<main>
{main}
</main>
{footer}
</div>
{CONTENTS_SCRIPT if direction == "index-c" and name == "post" else ""}
<p class="mockup-switch">Mockup only, not part of the design: {others} <a href="../index.html">all</a></p>
</body>
</html>
"""


def long_date(day):
    return f"{day:%B} {day.day}, {day.year}"


def post_list(date_text):
    rows = "".join(
        f'<li><time datetime="{day.isoformat()}">{date_text(day)}</time> '
        f'<a href="post.html">{html.escape(title)}</a></li>'
        for day, title in posts()
    )
    return f'<ul class="posts">{rows}</ul>'


def project_entries(projects, compact=False):
    rows = []
    for project in projects:
        links = "".join(
            f' <a href="{link["url"]}">{html.escape(link["text"])}</a>'
            for link in project.get("links", [])
        )
        name = f'<a href="{project["repo"]}">{html.escape(project["name"])}</a>'
        description = html.escape(" ".join(project["description"].split()))
        forms = html.escape(", ".join(project["forms"]))
        if compact:
            rows.append(f'<li><span class="name">{name}</span> <span class="description">{description}</span></li>')
        else:
            rows.append(
                f'<li><h2>{name}</h2><p class="description">{description}</p>'
                f'<p class="forms">{forms}{links}</p></li>'
            )
    return f'<ul class="projects">{"".join(rows)}</ul>'


def home(direction, projects):
    if direction in VARIANTS:
        presentations = "".join(
            f'<li><time datetime="{month}">{month}</time> <a href="{url}">{html.escape(title)}</a></li>'
            for title, url, month in PRESENTATIONS
        )
        sections = {
            "writing": "<section><h2>Writing</h2>" + post_list(lambda day: day.isoformat()) + "</section>",
            "projects": '<section><h2><a href="projects.html">Projects</a></h2>'
            + project_entries(projects, compact=True)
            + "</section>",
            "projects-full": "<section><h2>Projects</h2>" + project_entries(projects) + "</section>",
            "presentations": f'<section><h2>Presentations</h2><ul class="posts">{presentations}</ul></section>',
            "contact": '<section><h2>Contact</h2><ul class="plain">'
            '<li><a href="mailto:contact@naleid.com">contact@naleid.com</a></li>'
            '<li><a href="https://github.com/tednaleid">GitHub</a></li>'
            '<li><a href="#">RSS feed</a></li></ul></section>',
        }
        return "".join(sections[name] for name in VARIANTS[direction]["sections"])
    date_text = long_date if direction == "document" else lambda day: day.isoformat()
    return f'<p class="intro">{INTRO}</p>' + post_list(date_text)


def post(direction):
    body = post_body()
    date_text = long_date(POST_DATE) if direction == "document" else POST_DATE.isoformat()
    toc = contents(body) if direction in VARIANTS else ""
    return (
        f'<article class="post"><header><h1>{POST_TITLE}</h1>'
        f'<p class="post-date"><time datetime="{POST_DATE.isoformat()}">{date_text}</time></p></header>'
        f'{toc}<div class="post-content">{body}</div></article>'
    )


def projects_page(projects):
    return (
        "<h1>Projects</h1>"
        '<p class="intro">Open source things I have been working on lately.</p>'
        + project_entries(projects)
        + '<p class="more">Older work is on <a href="https://github.com/tednaleid">GitHub</a>.</p>'
    )


def main():
    projects = yaml.safe_load((ROOT / "docs" / "_data" / "projects.yml").read_text())
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(ROOT / "mockups" / "css", OUT / "css")
    # posts reference images as /images/..., so they have to sit at the served root
    (OUT / "images").symlink_to(ROOT / "docs" / "images")
    for direction in DIRECTIONS:
        target = OUT / direction
        target.mkdir()
        (target / "home.html").write_text(page(direction, "home", "Ted Naleid's Notes", home(direction, projects)))
        (target / "post.html").write_text(page(direction, "post", POST_TITLE, post(direction)))
        (target / "projects.html").write_text(page(direction, "projects", "Projects", projects_page(projects)))
    rows = "".join(
        f'<li>{label}: <a href="{slug}/home.html">home</a>, <a href="{slug}/post.html">post</a>, '
        f'<a href="{slug}/projects.html">projects</a></li>'
        for slug, label in DIRECTIONS.items()
    )
    (OUT / "index.html").write_text(
        f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Redesign mockups</title>'
        f"<h1>Redesign mockups</h1><ul>{rows}</ul></html>"
    )


main()
