---
description: See how Alex’s home media server evolved from 2022 to 2024, with hardware lists, storage choices and the containers each build ran.
---

# Alex's PMS Stack

My media server ran on an Intel Core i5-8500 for years. In May 2024 I upgraded to an i5-13600K and tried NixOS in place of Proxmox. Use the dated tabs below to compare the hardware, storage and apps in each build.

!!! info
    Access the living and breathing repository I use to configure all my infrastructure on GitHub at [ironicbadger/infra](https://github.com/ironicbadger/infra).

## On this day in history

=== "May 2024"

    A big upgrade this month. The venerable i5-8500 based system has been upgraded to an i5-13600k and a Supermicro X13SAE-F motherboard. The existing HBA, an LSI 8 port variant, has been replaced with an LSI 16 port card as I added 3x 4tb 2.5" SSDs for download unpacking and other IOP intensive duties.

    I've replaced Proxmox with NixOS for the past 2-3 months and am still very much in the experimenting phase. However, it's been quite stable and a very pleasant administration experience so far.

    ## May 2024
    ### Hardware

    | Device       | Model                                                  | Reason                                                                                                                     |
    | ------------ | ------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------- |
    | CPU          | [Intel i5-13600k](https://amzn.to/4dvu7JD)             | iGPU with built-in [Quicksync](../06-hardware/intel-quicksync.md) transcoding hardware                                        |
    | Motherboard  | [SUPERMICRO MBD-X13SAE-F](https://amzn.to/4b71X64)       | IPMI + iGPU support. [Motherboard upgrade video](https://youtu.be/1pvUYpEyeYw?si=lLzqTXX8WAZaYp7t) |
    | Case         | [Rosewill RSV-L4500](https://amzn.to/37eVqKS)          | The baseline standard for 4u rack mount cases that can hold a ton of hard drives for relatively cheap                 |
    | Memory       | [2x Kingston Server Premier 32GB 4800MT/s DDR5 ECC CL40 DIMM 2Rx8 Hynix M Server Memory - KSM48E40BD8KM-32HM](https://amzn.to/3RSyh4P) | 64GB is enough to run my entire production stack without being tempted to use it as a dev environment too                  |
    | Boot Drive   | [2x Samsung 500GB M.2 NVMe SSD](https://amzn.to/37kBI0l)  |    Running in a ZFS mirror configuration.                                                                                                                        |
    | HBA card     | [LSI 9300-16i HBA card](https://amzn.to/3UPYTWn)       | Connects up to 16 hard drives to a single PCIe 8x slot. |
    | Power Supply | [Seasonic PRIME 850 Gold](https://amzn.to/3OXvMLP)     | Electricity makes computer go brrrrrr. 850w is probably overkill for this use case. 5-600w would be adequate.              |
    | Hard Drives  | A mix of drives from 12-20tb                            | See [HDD purchasing methodology](../06-hardware/hdd-purchase-methodology.md) for more details                                 |

    ### Software

    | Type              | Product / Version                                          | Reason                                               |
    | ----------------- | ---------------------------------------------------------- | ---------------------------------------------------- |
    | OS                | [NixOS](../02-tech-stack/nixos.md)                    | "I do declare my Linux system declaratively!"               |
    | Parity            | [SnapRAID](../02-tech-stack/snapraid.md)                      | Increases uptime and fights bit-rot style corruption |
    | Critical data     | [ZFS](../02-tech-stack/zfs.md)   | Increasingly moving away from critical data on anything other than ZFS |
    | Drive pooling     | [mergerfs](../02-tech-stack/mergerfs.md)                      | Presents many disks under one mountpoint              |
    | Container runtime | [docker](../02-tech-stack/docker.md)                          | Is there another way to run software?               |
    | VM(s)             | [Home Assistant](../04-day-two/top10apps.md#2-home-assistant) | Hard to express how much utility Home Assitant provides   |

=== "August 2023"

    PMS wise the last 18 months have been very stable. The only changes have been cycling in and out a couple of hard drives. There's been a complete [rebuild](https://www.youtube.com/watch?v=nlB73DqNFxY) of the network around PMS with a 10 gigabit fiber upgrade in the Spring of 2023. January saw a "Jellyfin January" challenge on the Self-Hosted podcast which led to my ditching Plex almost entirely (except for Audiobooks for my wife). With the demise of Twitter and reddit, I've turned back to RSS - note the entry of FreshRSS and Wallbag in the containers section.

    Goals for the next year are to build a new server with more PCIe lanes to add more NVME storage to take better advantage of the 10gig network in the house now I'm editing a lot more video!

    ## August 2023
    ### Hardware

    | Device       | Model                                                  | Reason                                                                                                                     |
    | ------------ | ------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------- |
    | CPU          | [Intel i5 8500](https://amzn.to/3LMgZBH)               | iGPU with built-in [Quicksync](../06-hardware/intel-quicksync.md) transcoding hardware                                        |
    | Motherboard  | [ASRock Rack E3C246D4U](https://amzn.to/3LMh88d)       | IPMI + iGPU support. [Full ASRock Rack E3C246D4U write-up](https://blog.ktz.me/asrock-rack-e3c246d4u-the-perfect-media-server-motherboard/) |
    | Case         | [Rosewill RSV-L4500](https://amzn.to/37eVqKS)          | Pre-covid this case was often under $100 but at current prices of $200 and up, it's a tough recommendation                 |
    | Memory       | [Corsair DDR4 64GB - Non ECC](https://amzn.to/3w8LWcN) | 64GB is enough to run my entire production stack without being tempted to use it as a dev environment too                  |
    | Boot Drive   | [Samsung 500GB M.2 NVMe SSD](https://amzn.to/37kBI0l)  |                                                                                                                            |
    | Power Supply | [Seasonic PRIME 850 Gold](https://amzn.to/3OXvMLP)     | Electricity makes computer go brrrrrr. 850w is probably overkill for this use case. 5-600w would be adequate.              |
    | Hard Drives  | A mix of drives from 8-16tb                            | See [HDD purchasing methodology](../06-hardware/hdd-purchase-methodology.md) for more details                                 |

    ### Software

    | Type              | Product / Version                                          | Reason                                               |
    | ----------------- | ---------------------------------------------------------- | ---------------------------------------------------- |
    | OS                | [Proxmox 8.0](../02-tech-stack/proxmox.md)                    | ZFS support and VM UI is nice to have.               |
    | Parity            | [SnapRAID](../02-tech-stack/snapraid.md)                      | Increases uptime and fights bit-rot style corruption |
    | Drive pooling     | [mergerfs](../02-tech-stack/mergerfs.md)                      | Present many disks under one mountpoint              |
    | Container runtime | [docker](../02-tech-stack/docker.md)                          | Is there another way to run software?               |
    | VM(s)             | [Home Assistant](../04-day-two/top10apps.md#2-home-assistant) | Because turning lights on and off at the switch is so 200-late   |

    ### Containers

    | Container                                        | Purpose                                    | Relevant content link                                            |
    | ------------------------------------------------ | ------------------------------------------ | ---------------------------------------------------------------- |
    | [Traefik](https://traefik.io/)                   | Reverse proxy                              | [Traefik 101 Guide](../04-day-two/remote-access/traefik101.md)              |
    | [Jellyfin](https://jellyfin.org/)                | Media server - replacing Plex              | [Top 10 Apps - Jellyfin](../04-day-two/top10apps.md#1-jellyfin)             |
    | [Nextcloud](https://nextcloud.com/)              | An awesome self-hosted dropbox alternative | [Top 10 Apps - Nextcloud](../04-day-two/top10apps.md#5-nextcloud)        |
    | [Immich](https://github.com/immich-app/immich)   | Self-hosted photo and video backup         | - tbd -   |
    | [FreshRSS](https://freshrss.org/index.html)      | Self-hosted RSS and Atom feed aggregator   | - tbd -   |
    | [Wallabag](https://wallabag.org/)                | Save and classify articles. Read them later.   | - tbd -   |

    See the [container list for this build](https://github.com/IronicBadger/infra/blob/96d694e389173bbc65d64623e18fe9e080d4be3b/group_vars/morpheus.yaml#L294).

=== "May 2022"

    ## May 2022
    ### Hardware

    | Device       | Model                                                  | Reason                                                                                                                     |
    | ------------ | ------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------- |
    | CPU          | [Intel i5 8500](https://amzn.to/3LMgZBH)               | iGPU with built-in [Quicksync](../06-hardware/intel-quicksync.md) transcoding hardware                                        |
    | Motherboard  | [ASRock Rack E3C246D4U](https://amzn.to/3LMh88d)       | IPMI + iGPU support. [Full ASRock Rack E3C246D4U write-up](https://blog.ktz.me/asrock-rack-e3c246d4u-the-perfect-media-server-motherboard/) |
    | Case         | [Rosewill RSV-L4500](https://amzn.to/37eVqKS)          | Pre-covid this case was often under $100 but at current prices of $200 and up, it's a tough recommendation                 |
    | Memory       | [Corsair DDR4 64GB - Non ECC](https://amzn.to/3w8LWcN) | 64GB is enough to run my entire production stack without being tempted to use it as a dev environment too                  |
    | Boot Drive   | [Samsung 500GB M.2 NVMe SSD](https://amzn.to/37kBI0l)  |                                                                                                                            |
    | Power Supply | [Seasonic PRIME 850 Gold](https://amzn.to/3OXvMLP)     | Electricity makes computer go brrrrrr. 850w is probably overkill for this use case. 5-600w would be adequate.              |
    | Hard Drives  | A mix of drives from 8-14tb                            | See [HDD purchasing methodology](../06-hardware/hdd-purchase-methodology.md) for more details                                 |

    ### Software

    | Type              | Product / Version                                          | Reason                                               |
    | ----------------- | ---------------------------------------------------------- | ---------------------------------------------------- |
    | OS                | [Proxmox 7.2](../02-tech-stack/proxmox.md)                    | ZFS support and VM UI is nice to have.               |
    | Parity            | [SnapRAID](../02-tech-stack/snapraid.md)                      | Increases uptime and fights bit-rot style corruption |
    | Drive pooling     | [mergerfs](../02-tech-stack/mergerfs.md)                      | Present many disks under one mountpoint              |
    | Container runtime | [docker](../02-tech-stack/docker.md)                          | Is there another way to run software?               |
    | VM                | [Home Assistant](../04-day-two/top10apps.md#2-home-assistant) | Because turning lights on and off at the switch is so 200-late       |

    ### Containers

    | Container                                        | Purpose                                    | Relevant content link                                            |
    | ------------------------------------------------ | ------------------------------------------ | ---------------------------------------------------------------- |
    | [Traefik](https://traefik.io/)                   | Reverse proxy                              | [Traefik 101 Guide](../04-day-two/remote-access/traefik101.md)              |
    | [Authelia](https://www.authelia.com/)            | Basic auth frontend                        |                                                                  |
    | [Flame](https://github.com/pawelmalak/flame)     | Dashboard                                  |                                                                  |
    | [Plex](https://www.plex.tv/)                     | Media server                               | [Top 10 Apps - Plex](../04-day-two/top10apps.md)             |
    | [Tautulli](https://github.com/Tautulli/Tautulli) | Plex analytics                             |                                                                  |
    | [Nextcloud](https://nextcloud.com/)              | An awesome self-hosted dropbox alternative | [Top 10 Apps - Nextcloud](../04-day-two/top10apps.md#5-nextcloud)        |
    | [Smokeping](https://oss.oetiker.ch/smokeping/)   | Latency measurement and graphing tool      | [Top 10 Apps - Honorable mentions](../04-day-two/top10apps.md#honorable-mentions)   |
    | [Librespeed](https://librespeed.org/)            | Self-hosted speedtest tool                 | [Top 10 Apps - Honorable mentions](../04-day-two/top10apps.md#honorable-mentions) |

    See the [container list for this build](https://github.com/IronicBadger/infra/blob/afaa305b7ac398463ee6105f1f16056bb7b2a8ac/group_vars/morpheus.yaml#L277).

    ![motherboard](../images/hardware/asrockmobo.jpg)

=== "Pre 2022"

    ## Pre 2022
    ### Hardware

    | Device       | Model                                                  | Reason                                                                                                                     |
    | ------------ | ------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------- |
    | CPU          | [Intel i5 8500](https://amzn.to/3LMgZBH)               | iGPU with built-in [Quicksync](../06-hardware/intel-quicksync.md) transcoding hardware                                        |
    | Motherboard  | [ASRock Z370 Taichi](https://www.asrock.com/mb/intel/Z370%20Taichi/index.asp)       | My old desktop motherboard repurposed |
    | Case         | [Rosewill RSV-L4500](https://amzn.to/37eVqKS)          | A big old rack mount case with space for 12-15 3.5" spinners               |
    | Memory       | [Corsair DDR4 64GB - Non ECC](https://amzn.to/3w8LWcN) | 64GB is enough to run my entire production stack without being tempted to use it as a dev environment too                  |
    | Boot Drive   | [Samsung 500GB M.2 NVMe SSD](https://amzn.to/37kBI0l)  |                                                                                                                            |
    | Power Supply | [Seasonic PRIME 850 Gold](https://amzn.to/3OXvMLP)     | Electricity makes computer go brrrrrr. 850w is probably overkill for this use case. 5-600w would be adequate.              |
    | Hard Drives  | A mix of drives from 8-14tb                            | See [HDD purchasing methodology](../06-hardware/hdd-purchase-methodology.md) for more details                                 |

    ### Software

    | Type              | Product / Version                                          | Reason                                               |
    | ----------------- | ---------------------------------------------------------- | ---------------------------------------------------- |
    | OS                | [Proxmox](../02-tech-stack/proxmox.md)                    | ZFS support and VM UI is nice to have.               |
    | Parity            | [SnapRAID](../02-tech-stack/snapraid.md)                      | Increases uptime and fights bit-rot style corruption |
    | Drive pooling     | [mergerfs](../02-tech-stack/mergerfs.md)                      | Present many disks under one mountpoint              |
    | Container runtime | [docker](../02-tech-stack/docker.md)                          | Is there another way to run software?               |
    | VM                | [Home Assistant](../04-day-two/top10apps.md#2-home-assistant) | Because turning lights on and off at the switch is so 200-late       |

## Network Diagram

![ktz-network-diagram-2023](../images/diagrams/ktz-network-diagram-2023.png)
