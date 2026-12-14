# ironicbadger/pms-wiki

You can find the full site at [perfectmediaserver.com](https://perfectmediaserver.com).

## Abstract

Perfect Media Server began life as a series of blog posts over at [blog.linuxserver.io](https://www.linuxserver.io/blog/tag:perfectmediaserver). Those posts continue to be very popular, but a blog post can only get you so far. Therefore, I introduce perfectmediaserver.com - a wiki format information repository detailing all you need to know to build a free, open, and modular media server that will last for years to come.

The primary technologies we recommend are [Linux](https://www.linux.org/), Containers (via [docker](https://www.docker.com/) and managed using [docker-compose](https://docs.docker.com/compose/)), [Proxmox](https://www.proxmox.com/en/), [mergerfs](https://github.com/trapexit/mergerfs/), [SnapRAID](http://www.snapraid.it/) and [ZFS](https://zfsonlinux.org/).

You can find the original blog series of PMS here:

- [Perfect Media Server (2016 Edition) - The Original Article](https://blog.linuxserver.io/2016/02/02/the-perfect-media-server-2016/)
- [Perfect Media Server (2017 Edition) - Extensive video guides](https://blog.linuxserver.io/2017/06/24/the-perfect-media-server-2017/)
- [Perfect Media Server (2019 Edition) - Boring is reliable + adding ZFS](https://blog.linuxserver.io/2019/07/16/perfect-media-server-2019/)
- [Perfect Media Server (2020 Edition) - Launching perfectmediaserver.com](https://blog.ktz.me/the-perfect-media-server-2020-edition/)

If you're looking to build a media server, then you've come to the right place. This site documents the many aspects of building a media server using Free and Open Source Software wherever possible.

## Usage

If writing and wanting to run a local copy of the wiki with live reload, run:

```bash
just serve
```

or

```bash
pip3 install -U -r requirements.txt

mkdocs serve
```

In both cases the site will be available at `localhost:8000`.

To test the nginx image locally:

```bash
docker compose up --build
```

## Deployment

A push to `main` starts **Build Pages site** in GitHub Actions. After the build passes, **Publish Cloudflare Pages** uploads the checked static files to `pms-wiki.pages.dev`.

Pull requests from branches in this repository get a preview at `pr-<number>.pms-wiki.pages.dev`. Open the publish run summary for the URL of that specific build. Pull requests from forks run the build checks only.

To check the upload locally, install the dependencies above and Cairo for social cards. Run these commands from the repository root with a fresh output directory.

```bash
mkdocs build --strict --clean
python tools/prepare_pages.py pages-dist
```

The publisher uses the `pages` GitHub environment on `main`. Keep the Cloudflare token in its `CLOUDFLARE_API_TOKEN` secret and the account ID in its `CLOUDFLARE_ACCOUNT_ID` variable. The build needs neither.

## Contributing

To contribute, open a PR, and I will review it. Gratefully received!
