---
description: Learn what the Linux kernel and distributions do, then explore the storage and container tools used in Perfect Media Server.
---

# Linux

![Tux, the Linux mascot](../../images/logos/tux.png){ align=right width="104" }

[Linux](https://linux.org) is the kernel at the heart of every server build in this guide. It manages the hardware that your storage, networking and containers rely on.

The project was founded in 1991 as a personal project by Linus Torvalds (hence the name Linux). Linux powers many of the worlds computers, is the basis of the Android kernel and is perhaps the ultimate unsung hero of modern computing times. Here is a full [history of Linux](https://en.wikipedia.org/wiki/History_of_Linux) if you're curious.

!!! info
    When we refer to "Linux", we are technically referring to the Linux kernel.

    A "distribution" is the Linux kernel paired with the required packages to make a system boot, connect to the network, display video and so on.

## The Technology Stack for PMS

+ [Proxmox](../proxmox.md)
+ [NixOS](../nixos.md)
+ Data and Storage
    + [mergerfs](../mergerfs.md)
    + [SnapRAID](../snapraid.md)
    + [ZFS](../zfs.md)
+ containers
    + [docker](../docker.md) - container runtime
    + [docker-compose](../docker-compose.md) - container management

## Which distro should I pick?

See [installation](../../03-installation/index.md).
