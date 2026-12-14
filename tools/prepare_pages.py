"""Stage the static MkDocs output for Cloudflare Pages in a new directory."""

import json
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

SITE = Path("site")
ALLOWED = set(".png .jpg .jpeg .gif .webp .svg .js .html .css .gz .xml .json .sh .ico .woff .woff2 .txt .pdf".split())
TRACKER = '<script defer data-domain="perfectmediaserver.com" src="https://plausible.ktz.cloud/js/plausible.js"></script>'
GATED = """<script>if(location.hostname==="perfectmediaserver.com"){const s=document.createElement("script");s.dataset.domain="perfectmediaserver.com";s.src="https://plausible.ktz.cloud/js/plausible.js";document.head.appendChild(s)}</script>"""
GUIDES = ("mergerfs", "snapraid", "docker", "docker-compose", "proxmox", "zfs")


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        link = attrs.get("href" if tag == "a" else "src")
        if link:
            self.links.add(link)


def check_links(root):
    """Catch broken links in raw HTML and templates that bypass Markdown validation."""
    pages = {}
    for path in root.rglob("*.html"):
        page = PageLinks()
        page.feed(path.read_text(encoding="utf-8"))
        page.close()
        pages[path] = page

    errors = []
    for path, page in pages.items():
        source = path.relative_to(root).as_posix()
        for link in page.links:
            url = urlsplit(urljoin("/" + source, link))
            if url.scheme or url.netloc:
                continue
            target = root / unquote(url.path).lstrip("/")
            if target.is_dir():
                target /= "index.html"
            if not target.is_file() or (
                target in pages and url.fragment and unquote(url.fragment) not in pages[target].ids
            ):
                errors.append(f"{source} -> {link}")
    if errors:
        raise SystemExit("Broken internal links:\n" + "\n".join(sorted(errors)))


def prepare(destination):
    if not (SITE / "index.html").is_file():
        raise SystemExit("Run mkdocs build first")
    destination.mkdir()
    for path in SITE.rglob("*"):
        relative = path.relative_to(SITE)
        if path.is_symlink() or any(part.startswith(".") for part in relative.parts):
            raise SystemExit(f"Unexpected site entry: {path}")
        if not path.is_file() or path.suffix in {".bak", ".psd", ".map"}:
            continue
        if path.suffix.lower() not in ALLOWED or path.stat().st_size >= 25 * 1024 * 1024:
            raise SystemExit(f"Review asset before deployment: {path}")
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if path.suffix == ".html":
            html = path.read_text(encoding="utf-8")
            if html.count(TRACKER) != 1:
                raise SystemExit(f"Unexpected Plausible markup in {path}")
            html = html.replace(TRACKER, GATED)
            target.write_text(html, encoding="utf-8")
        else:
            shutil.copyfile(path, target)

    check_links(destination)
    required = ["404.html", "assets/images/social/index.png", "scripts/install_mergerfs.sh",
                "scripts/install_snapraid.sh", *(f"02-tech-stack/{name}/index.html" for name in GUIDES)]
    for item in required:
        if not (destination / item).stat().st_size:
            raise SystemExit(f"Empty file: {item}")
    if not json.loads((destination / "search/search_index.json").read_text())["docs"]:
        raise SystemExit("Empty search index")

    (destination / "_headers").write_text(
        "/scripts/*\n  Content-Type: text/plain; charset=utf-8\n  X-Content-Type-Options: nosniff\n"
    )
    redirects = [f"/tech-stack/{guide}{suffix} /02-tech-stack/{guide}/ 301"
                 for guide in GUIDES for suffix in ("", "/")]
    (destination / "_redirects").write_text("\n".join(redirects) + "\n")
    print(f"Staged {len(list(destination.rglob('*.html')))} HTML pages for Cloudflare Pages")


if __name__ == "__main__":
    prepare(Path(sys.argv[1]))
