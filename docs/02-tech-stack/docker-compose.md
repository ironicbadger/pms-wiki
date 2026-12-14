---
description: Define a self-hosted LibreSpeed container in a Compose YAML file and start it from the command line.
---

# Docker Compose

[Docker Compose](https://docs.docker.com/compose/) lets you describe an application’s containers, ports and storage in a YAML file. Running `docker compose up -d` starts the services in the background. Six months later, that file tells you exactly how you set them up.

The examples use `docker compose`. Older guides may show the standalone `docker-compose` command.

Familiarise yourself with the [compose docs](https://docs.docker.com/compose/) as it is a very valuable tool on the belt of any self-hoster. I use it daily and it completely removes the need for any kind of container UI layer like portainer. Manage your config files via git (being careful not to commit any secrets) and you'll have a system that lasts for years. See [this video](https://www.youtube.com/watch?v=CUh8FDLbj8M) I made on how I manage my compose files using Ansible if you're curious.

Here’s how I update several containers at once with Docker Compose.

<figure markdown="span">
  ![Updating containers with Docker Compose in a terminal](../images/assets/compose.gif){ width="1280" }
</figure>

## How do I use docker compose?

Here is an example `compose.yaml` snippet for [Librespeed](https://github.com/librespeed/speedtest), a self-hosted speed test app.

```yaml
---
services:
  librespeed:
    image: linuxserver/librespeed
    container_name: librespeed
    ports:
      - 8008:80
    environment:
      - PUID=1001
      - PGID=1001
      - TZ=America/New_York
      - MODE=standalone
      - TELEMETRY=true
      - PASSWORD=badger1
```

YAML[^1] uses spaces for indentation. Line up entries at the same level and indent nested entries further.

To create the container defined above copy and paste the above into a file placed at `~/compose.yaml`, run `docker compose up -d` and watch. When the output has finished updating, your Librespeed container will be accessible at `serverip:8008`. Try it out!

[^1]: [YAML.org - Spec](https://yaml.org/spec/)
