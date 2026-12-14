---
description: Choose between Proxmox, NixOS and Ubuntu for a home media server and find the step-by-step Proxmox installation guide.
---

# Installation

## Which distro should I pick?

For a new build, I recommend **Proxmox**. I use it throughout my homelab, including [my own media server](../01-overview/alexs-example-builds.md).

[Install PMS on Proxmox :material-arrow-right:](manual-install-proxmox.md){ .md-button .md-button--primary }

If you're weighing other options, consider how you want to manage storage, run applications and update the OS. You can also compare [NixOS](#nixos) and [Ubuntu](#ubuntu) below.

If you’re comparing dedicated NAS platforms, see the [NAS software comparison](../01-overview/nas-software-comparison.md).

## Proxmox

[Proxmox](../02-tech-stack/proxmox.md) gives you ZFS support out of the box. You can manage virtual machines and LXC containers from a web browser, automate tasks through the API and cluster multiple servers together.

!!! success "Proxmox is the right choice for you if:"

    1. You like a stable Debian base
    2. You want to run Virtual Machines
    3. You want to run LXC containers
    4. You want to use ZFS
    5. You'd like to cluster multiple servers together
    6. The idea of NixOS is a bit much yet

## NixOS

[NixOS](../02-tech-stack/nixos.md) lets you describe your system in configuration files. That makes it easier to reproduce a build, but expect a learning curve if you're used to managing a server by hand.

!!! success "NixOS is the right choice for you if:"

    1. You enjoy a simple, declaratively configured system
    2. You enjoy writing code or are already a developer
    3. You don't mind sharp edges when it comes to cryptic error messages and lacking documentation
    4. Repeatable builds matter to you
    5. You're just curious

## Ubuntu

[Ubuntu](https://ubuntu.com) was the original recommendation after Debian. If you're already comfortable with Ubuntu Server, you can follow the [archived Ubuntu installation guide](manual-install-ubuntu.md). It covers the full build, but some steps are specific to older releases.

!!! success "Ubuntu is the right choice for you if:"

    1. You're already running it and are happy with it
    2. You want a faster update cycle than Proxmox provides
    3. You like the 2 year LTS release cadence
    4. You need ZFS without resorting to DKMS
    5. You don't mind Snaps being part of a server OS
    6. You don't mind Canonical marketing to you in the terminal
