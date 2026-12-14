---
description: Compare Intel CPUs for hardware video transcoding on a media server using Quick Sync benchmark results from the community.
---

# Intel Quick Sync

Intel Quick Sync Video (QSV) uses the media hardware in compatible Intel processors to encode and decode video. For a Jellyfin or Plex server, that can free up the CPU when a client needs a different video format.

[My server](../01-overview/alexs-example-builds.md) ran on an i5-8500 for years before I upgraded to an i5-13600K.

## Which CPU is the best?

Start with the codecs your clients need and the number of simultaneous transcodes you expect. In early 2024 the community and I ran hundreds of Quick Sync tests. Compare the results below or read [how we tested the CPUs](https://blog.ktz.me/the-best-media-server-cpu-in-the-world/).

<p align="center">
<img alt="igputop" src="/images/hardware/igpu-cpu-graph.png">
</p>

## Performance

Performance per watt is class leading too. In our testing it draws 10w or less under full load and 0w at idle. Compare this to a discrete GPU which often requires 20w+ just to sit at idle, never mind under load! Then there's the upfront cost of hardware to support a discrete GPU. You need a motherboard with enough PCIe slots, PSU plugs, a big enough case, and so on. Having the media encoder built-in to the CPU is just so convienent!

## Playback

Modern applications for media playback like [Jellyfin](https://jellyfin.org/) and [Plex](https://www.plex.tv/) support QSV for hardware transcoding. Unfortunately Plex lock it behind a paid Plex Pass option but it is well supported.

More info is available in the [Plex hardware acceleration guide](../05-advanced/passthrough-igpu-gvtg.md#plex-hardware-acceleration).
