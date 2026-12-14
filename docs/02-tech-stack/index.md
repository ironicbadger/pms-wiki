---
description: See how Linux, Proxmox, mergerfs, SnapRAID, ZFS and Docker fit together in a home media server.
---

# The PMS tech stack

A media server needs an operating system, a way to store files and applications to serve them. Here's how the pieces fit together.

## Operating system

Start with [Linux](os/linux.md). I use [Proxmox](proxmox.md) to manage virtual machines and containers. If you prefer to describe your system in configuration files, take a look at [NixOS](nixos.md).

## Storage

- [mergerfs](mergerfs.md) combines directories on separate drives into a single view.
- [SnapRAID](snapraid.md) calculates parity on a schedule to help recover from drive failures.
- [ZFS](zfs.md) combines a filesystem and volume manager with checksums and snapshots.

See [how I combine ZFS and mergerfs](../05-advanced/combine-zfs-and-others.md) and [how to plan backups](../04-day-two/backups.md).

## Applications

[Docker](docker.md) runs applications in containers. [Docker Compose](docker-compose.md) keeps their settings together in a YAML file. [Podman](podman.md) is another container runtime.

Ready to build? [Choose your installation path](../03-installation/index.md).
