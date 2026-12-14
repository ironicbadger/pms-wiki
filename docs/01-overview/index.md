---
description: Build your own Linux media server with open-source software.
---

# What is "Perfect Media Server"?

Perfect Media Server (PMS) is a guide to building your own Linux media server with open-source software.

Under the hood, it's built around the following technologies:

+ [Linux](../02-tech-stack/os/linux.md)
    + [Proxmox](../02-tech-stack/proxmox.md)
+ Data and Storage
    + [mergerfs](../02-tech-stack/mergerfs.md)
    + [SnapRAID](../02-tech-stack/snapraid.md)
    + [ZFS](../02-tech-stack/zfs.md)
+ Containers
    + [Docker](../02-tech-stack/docker.md) - container runtime
    + [Docker Compose](../02-tech-stack/docker-compose.md) - container management

## The requirements

Media servers often run around the clock, manage multiple drives and host apps like Plex and Nextcloud. See the [top 10 self-hosted apps](../04-day-two/top10apps.md) for ideas. Here’s what I want from my server.

* Act as a NAS type device serving files across the network
* Support the primary use-case of "write once - read many" for media files
* Support hard drives of differing / mismatched sizes
* Enable incremental upgrading of hard drives in batches as small as one
* Each drive should have a separately readable filesystem with no striping of data
* Pool multiple hard drives under a single mount point for reads and writes
* Spin up only the drive(s) in use
* Provide fault tolerance to protect against (inevitable) hard drive failure
* Checksum files to guard against bitrot
* Saturate a gigabit LAN connection
* Run multiple applications at once using containers

PMS takes a little more work to set up, but you control the system and can change one component at a time.

## How do I dive in?

1. See [my example build](alexs-example-builds.md) to get a feel for the hardware.
2. Explore [the tech stack](../02-tech-stack/index.md) to decide how to manage storage and run apps.
3. [Choose an operating system](../03-installation/index.md) or go straight to the [Proxmox walkthrough](../03-installation/manual-install-proxmox.md).

Press ++slash++ to search from any page.

You can find me on the [Self-Hosted podcast Discord server](https://discord.gg/efhGsp75dx) or [Twitter](https://twitter.com/ironicbadger) where I'm @IronicBadger if you have questions, concerns or feedback about the site. Please also consider contributing [via PR](https://github.com/IronicBadger/pms-wiki/) if you find something that needs fixing.

## Why did you write this?

This project was born out of a period in my life between 2011 and 2016 where I discovered network attached storage and lost some important data to a cursed 1.5tb Seagate hard drive. I took a fairly typical journey down the rabbit hole starting out with a Drobo, then a Synology, then unRAID before finally deciding to go it alone and piece together my own solution on top of [Linux](../02-tech-stack/os/linux.md).

During this period I discovered Linux, the world of open-source and everything that enabled. Open-source has fundamentally changed my life for the better. From 2018 - 2023 I had the honor of working for Red Hat along my journey of helping to further that FOSS mission. As of August 2023, I now work for [Tailscale](https://tailscale.com).

PMS is my own personal project to give back to the community knowledge that so many others helped me learn - life changing skills and knowledge about building and managing my own servers and infrastructure. Thank you if you were one of those who helped me along the way - this site is for you.

## About the Author

![alex](../images/assets/alex.jpg){: align=right width=230 }

perfectmediaserver.com is written and maintained by [Alex Kretzschmar](https://www.linkedin.com/in/alex-kretzschmar/) (aka [@IronicBadger](https://twitter.com/ironicbadger)) plus some awesome [contributors](https://github.com/IronicBadger/pms-wiki/graphs/contributors).

Alex is a Developer Advocate at Tailscale. Has a YouTube channel - [KTZ Systems](https://www.youtube.com/@ktzsystems). Alex writes technical posts over at [blog.ktz.me](https://blog.ktz.me) covering topics from Homelab to Infrastructure as Code to electronics to Home Automation.

You can find a full list of his various online presences over at [alex.ktz.me](https://alex.ktz.me).
