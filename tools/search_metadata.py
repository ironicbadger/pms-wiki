"""Derive canonical URLs, sitemap dates and structured data from MkDocs pages."""

from pathlib import PurePosixPath
from urllib.parse import urljoin

from mkdocs.plugins import event_priority


@event_priority(-50)
def on_page_markdown(markdown, *, page, config, files):
    # Run after git-revision-date-localized adds the source revision date.
    page.update_date = page.meta.get("git_revision_date_localized_raw_iso_date")
    # The legacy Linux URL is a symlink. Keep it readable without indexing it twice.
    if page.file.src_uri == "02-tech-stack/os/index.md":
        page.meta["search"] = {"exclude": True}
        page.meta["is_alias"] = True
        page.canonical_url = urljoin(config.site_url, "02-tech-stack/os/linux/")
    return markdown


def breadcrumbs(page, config, files):
    """Use real section landing pages, skipping folders without an index."""
    links = {config.site_url: config.site_name}
    indexes = {f.src_uri: f for f in files if f.src_uri.endswith("/index.md")}
    for folder in reversed(PurePosixPath(page.file.src_uri).parents):
        index = indexes.get(str(folder / "index.md"))
        if index and index.page and not index.page.meta.get("is_alias"):
            links[index.page.canonical_url] = index.page.title
    links[page.canonical_url] = page.title
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": n, "name": title, "item": url}
            for n, (url, title) in enumerate(links.items(), 1)
        ],
    }


def on_page_context(context, *, page, config, nav):
    """Build linked Schema.org entities from the same data readers see."""
    if page.meta.get("is_alias") or not page.canonical_url:
        return
    root = config.site_url
    source = page.file.src_uri
    author = {
        "@type": "Person",
        "@id": urljoin(root, "#author"),
        "name": config.site_author,
        "url": urljoin(root, "#author"),
        "sameAs": [
            profile["link"] for profile in config.extra["social"]
            if profile["icon"].startswith("fontawesome/brands/")
        ],
    }
    site = {
        "@type": "WebSite",
        "@id": urljoin(root, "#website"),
        "name": config.site_name,
        "url": root,
        "publisher": author,
    }
    graph = []
    if source == "index.md":
        graph.append(site)
    else:
        graph.append(breadcrumbs(page, config, context["pages"]))
        if source not in ("blog/index.md", "jellyfinjune/index.md"):
            post = source.startswith("blog/posts/")
            heading = next((h.title for h in page.toc if h.level == 1), page.title)
            # Match the built-in Material social card path for pages and indexes.
            suffix = "/index.html" if config.use_directory_urls and not page.is_index else ".html"
            card = page.file.dest_uri.removesuffix(suffix) + ".png"
            article = {
                "@type": "BlogPosting" if post else "TechArticle",
                "@id": page.canonical_url + "#article",
                "mainEntityOfPage": page.canonical_url,
                "isPartOf": {"@id": site["@id"]},
                "headline": heading,
                "image": urljoin(root, "assets/images/social/" + card),
                "description": page.meta.get("description", config.site_description),
                "inLanguage": config.theme["language"],
                "publisher": author,
            }
            # Community reviews have their own bylines.
            if page.meta.get("author", config.site_author) == config.site_author:
                article["author"] = {"@id": author["@id"]}
            if post:
                article["datePublished"] = page.config.date.created.date().isoformat()
            if page.update_date:
                article["dateModified"] = str(page.update_date)
            graph.append(article)
    context["structured_data"] = {"@context": "https://schema.org", "@graph": graph}
