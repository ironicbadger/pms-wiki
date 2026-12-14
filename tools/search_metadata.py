"""Keep MkDocs canonical URLs and sitemap dates aligned with source pages."""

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
