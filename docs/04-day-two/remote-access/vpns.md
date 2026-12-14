---
description: Compare WireGuard, Tailscale and OpenVPN for remote access to a home server, with a video on using DNS across multiple sites.
---

# VPNs

VPNs are common place these days. Many folks use them to pretend to be in a country they are not to avoid geoblocks with streaming services or to connect to their place of work. They can also be used to hide your immediate identity online so are often used to sail the seven seas and should _definitely_ be used on any kind of public wifi.

We can use VPNs for more than this though. By using a VPN to secure the traffic passing in and out of our firewall we largely avoid the need to open ports in our firewall which we already established is bad security practice unless absolutely neccessary.

## WireGuard VPN

[WireGuard](https://www.wireguard.com/) is a VPN that uses public keys to identify peers. It joined the Linux kernel in [version 5.6](https://arstechnica.com/gadgets/2020/01/linus-torvalds-pulled-wireguard-vpn-into-the-5-6-kernel-source-tree/). The project publishes a [quick start guide](https://www.wireguard.com/quickstart/) and [performance comparisons](https://www.wireguard.com/performance/).

## Tailscale

![Tailscale](../../images/logos/tailscale-light.svg#only-light){ align=right width="115" }
![Tailscale](../../images/logos/tailscale-dark.svg#only-dark){ align=right width="115" }

[Tailscale](https://tailscale.com/selfhosted/) is a mesh VPN that uses Wireguard under the hood. It works like an [overlay network](https://tailscale.com/blog/how-tailscale-works/) between the computers of your networks - using [NAT traversal](https://tailscale.com/blog/how-nat-traversal-works/).

Tailscale's control server works as an exchange point of Wireguard public keys for the nodes in the Tailscale network. It assigns the IP addresses of the clients, creates the boundaries between each user, enables sharing machines between users, and exposes the advertised routes of your nodes.

A Tailscale network (tailnet) is private network which Tailscale assigns to a user in terms of private users or an organisations.

!!! info "Disclosure Statement"
    In the interests of being as transparent as possible you should know that I liked Tailscale so much I got a job there in August 2023! I'm now a Developer Advocate at Tailscale.

To assuage those worried about the control server being a closed source, hosted service, there is Headscale. [Headscale](https://github.com/juanfont/headscale) aims to implement a self-hosted, open source alternative to the Tailscale control server. Headscale has a narrower scope and an instance of Headscale implements a single Tailnet, which is typically what a single organisation, or home/personal setup would use.

<p align="center">
<figure markdown>
<iframe loading="lazy" width="740" height="415" src="https://www.youtube.com/embed/Uzcs97XcxiE" title="Routing traffic between sites with Tailscale MagicDNS" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
<figcaption>Here's how I use Tailscale's MagicDNS feature to route traffic across multiple physical sites.</figcaption>
</figure>
</p>

## OpenVPN

OpenVPN is pretty much limited to legacy infrastructure at this point. There is very little reason to consider standing up a new instance of OpenVPN.
