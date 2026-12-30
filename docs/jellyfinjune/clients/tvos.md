---
description: Compare Jellyfin clients for Apple TV by price, features and reported support for video codecs, HDR, audio and subtitles.
---

# Jellyfin tvOS client buyer's guide

Which Jellyfin client should you use on Apple TV? Start with [Swiftfin](#swiftfin) for the official app, [Infuse](#infuse) for a mixed library, or [Neptune](#neptune) for detailed control over HDR and audio. If you have Blu-ray rips, check [Dolby Vision profiles](#video-and-hdr-support) and [audio output](#audio-and-subtitle-support) before buying.

!!! info "Public information checked 14 December 2026"
    The versions and prices below come from US App Store listings. Apple TV listings take priority over shared Apple listings. Features can depend on the device, player, subscription and server settings. The [episode](../e04.md) describes earlier builds. This update reviews documentation and release notes, without new playback tests. VidHub was added after the episode.

## Legend

<div class="pill-legend">
<div><span class="guide-pill codec-exact">Detailed list</span><span>Names specific formats across several categories.</span></div>
<div><span class="guide-pill codec-partial">Partial list</span><span>Headline formats, but no full table.</span></div>
<div><span class="guide-pill codec-broad">Broad claim</span><span>Broad player support claim without an inventory.</span></div>
<div><span class="guide-pill codec-unknown">Unknown</span><span>No public codec list found.</span></div>
<div><span class="guide-pill type-native">Jellyfin-first</span><span>Focused on a Jellyfin server.</span></div>
<div><span class="guide-pill type-aggregator">Aggregator</span><span>Multi-source player that can connect to Jellyfin.</span></div>
</div>

## Capability grid

Scroll sideways to compare features and prices. Select a client name to jump to its notes.

| Client | Best for | Type | Format detail | Notable features | Price |
| --- | --- | --- | --- | --- | --- |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/swiftfin.jpg" alt=""> [Swiftfin](#swiftfin) | Official baseline | <span class="guide-pill type-native">Jellyfin-first</span> | <span class="guide-pill codec-exact">Detailed list</span> | Live TV, recordings | Free |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/infuse.jpg" alt=""> [Infuse](#infuse) | Mixed media libraries | <span class="guide-pill type-aggregator">Aggregator</span> | <span class="guide-pill codec-exact">Detailed list</span> | Plex, Emby, Jellyfin, NAS, cloud, Trakt | Free + Pro |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/vidhub.jpg" alt=""> [VidHub](#vidhub) | Budget Infuse alternative | <span class="guide-pill type-aggregator">Aggregator</span> | <span class="guide-pill codec-partial">Partial list</span> | SMB, WebDAV, cloud, Plex, Emby, Jellyfin | Free + VIP |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/neptune.png" alt=""> [Neptune](#neptune) | HDR and audio controls | <span class="guide-pill type-aggregator">Aggregator</span> | <span class="guide-pill codec-exact">Detailed list</span> | Trident, Seerr, profiles | Free + Pro |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/zuno.jpg" alt=""> [Zuno](#zuno) | Multi-server playback | <span class="guide-pill type-aggregator">Aggregator</span> | <span class="guide-pill codec-exact">Detailed list</span> | Plex, Jellyfin, Emby, SMB | Free + Pro |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/jellysee.jpg" alt=""> [JellySee](#jellysee) | Seerr plus music | <span class="guide-pill type-native">Jellyfin-first</span> | <span class="guide-pill codec-exact">Detailed list</span> | Seerr, music, PiP, trickplay | $9.99 |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/jellytv.jpg" alt=""> [JellyTV](#jellytv) | Request/admin extras | <span class="guide-pill type-native">Jellyfin-first</span> | <span class="guide-pill codec-exact">Detailed list</span> | Seerr, Live TV, downloads | Free + Plus |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/moonfin.jpg" alt=""> [Moonfin](#moonfin) | Jellyfin and Emby libraries | <span class="guide-pill type-aggregator">Aggregator</span> | <span class="guide-pill codec-exact">Detailed list</span> | Music, books, Live TV/DVR, Seerr | Free |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/senplayer.jpg" alt=""> [SenPlayer](#senplayer) | Local files and IPTV | <span class="guide-pill type-aggregator">Aggregator</span> | <span class="guide-pill codec-partial">Partial list</span> | NAS, cloud, IPTV, Trakt | Free + Pro |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/plezy.jpg" alt=""> [Plezy](#plezy) | Plex, Jellyfin and Emby | <span class="guide-pill type-aggregator">Aggregator</span> | <span class="guide-pill codec-exact">Detailed list</span> | Live TV, profiles, discovery | $5.99 |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/reefy.jpg" alt=""> [Reefy](#reefy) | tvOS-only Swiftfin fork | <span class="guide-pill type-native">Jellyfin-first</span> | <span class="guide-pill codec-broad">Broad claim</span> | VLC, surround downmix | $1.99 |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/techdad.jpg" alt=""> [TechDad Player](#techdad-player) | Lightweight playback | <span class="guide-pill type-aggregator">Aggregator</span> | <span class="guide-pill codec-partial">Partial list</span> | Emby, Jellyfin, local files | Free + Pro |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/streamyfin.jpg" alt=""> [Streamyfin](#streamyfin) | Open-source Jellyfin video | <span class="guide-pill type-native">Jellyfin-first</span> | <span class="guide-pill codec-broad">Broad claim</span> | Downloads, plugin settings, Seerr | Free |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/stingray.jpg" alt=""> [Stingray](#stingray) | Native track controls | <span class="guide-pill type-native">Jellyfin-first</span> | <span class="guide-pill codec-partial">Partial list</span> | Quality/audio/subtitle controls | Free + extras |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/oopsplayer.jpg" alt=""> [OopsPlayer](#oopsplayer) | Many source types | <span class="guide-pill type-aggregator">Aggregator</span> | <span class="guide-pill codec-partial">Partial list</span> | SMB, WebDAV, cloud, IPTV | Free + Pro |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/liquidfin.jpg" alt=""> [LiquidFin](#liquidfin) | Music, books, admin extras | <span class="guide-pill type-native">Jellyfin-first</span> | <span class="guide-pill codec-partial">Partial list</span> | Music, audiobooks, Live TV, Jellyseerr | Free + Pro |
| <img class="mini-client-logo" src="/images/jellyfinjune/clients/tvos/nostalgex.jpg" alt=""> [Nostalgex](#nostalgex) | Channel-surfing your library | <span class="guide-pill type-aggregator">Aggregator</span> | <span class="guide-pill codec-partial">Partial list</span> | EPG-style channels | Free + extras |

## Advanced playback matrix

The tables cover **playback**, including remuxing (changing the container) and local decoding. A tick does not guarantee direct play, hardware acceleration or an unchanged signal at your receiver. Select a client name for its sources and player-specific limits.

- <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> A listing, release note or playback guide names the format.
- <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> Conditional, indirect or older evidence. Check the client notes.
- <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> No specific evidence found. Support is unknown.

### Video and HDR support

Dolby Vision Profile 7 is common on UHD Blu-ray rips. [Neptune](#neptune) and [Moonfin](#moonfin) describe converting it during playback. [Swiftfin](#swiftfin) documents a fallback for Profile 7.6. These paths can produce different pictures from the same file.

| Client | HEVC | AV1 | VP9 | MKV | HDR10+ | HLG | Dolby Vision | DV profiles |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | --- |
| [Swiftfin](#swiftfin) | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | P5, P8.1, P8.4 |
| [Infuse](#infuse) | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | P5, P8 |
| [VidHub](#vidhub) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | – |
| [Neptune](#neptune) | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | P5, P7 converted, P8 |
| [Zuno](#zuno) | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | – |
| [JellySee](#jellysee) | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | P7 |
| [JellyTV](#jellytv) | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | P7 remux, P8 |
| [Moonfin](#moonfin) | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | P7 to P8.1 |
| [SenPlayer](#senplayer) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | – |
| [Plezy](#plezy) | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | P8 |
| [Reefy](#reefy) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | – |
| [TechDad Player](#techdad-player) | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | – |
| [Streamyfin](#streamyfin) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | – |
| [Stingray](#stingray) | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | – |
| [OopsPlayer](#oopsplayer) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | P5, P7 (Pro) |
| [LiquidFin](#liquidfin) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | – |
| [Nostalgex](#nostalgex) | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | P5 |

### Audio and subtitle support

**Playing TrueHD and passing it through are different.** A client can decode the soundtrack to multichannel PCM while losing Atmos height information. For example, [Infuse](#infuse) documents Atmos with E-AC3, and [Neptune](#neptune) describes 7.1 decoding for TrueHD Atmos. The receiver output column gives the specific claim or limitation where available.

| Client | AC3 | EAC3 | Atmos | TrueHD | DTS | DTS-HD | Receiver output | ASS/SSA | PGS |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| [Swiftfin](#swiftfin) | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | – | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> |
| [Infuse](#infuse) | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | E-AC3 Atmos, PCM | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> |
| [VidHub](#vidhub) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | Atmos claimed | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> |
| [Neptune](#neptune) | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | E-AC3 Atmos, 7.1 PCM | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> |
| [Zuno](#zuno) | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | Atmos, compatible setups | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> |
| [JellySee](#jellysee) | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | 7.1.4 or lossless audio | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> |
| [JellyTV](#jellytv) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | E-AC3 conversion | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> |
| [Moonfin](#moonfin) | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | TrueHD/DTS via PCM | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> |
| [SenPlayer](#senplayer) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | Atmos claimed | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> |
| [Plezy](#plezy) | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | TrueHD passthrough claimed | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> |
| [Reefy](#reefy) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | Surround passthrough claimed | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> |
| [TechDad Player](#techdad-player) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | – | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> |
| [Streamyfin](#streamyfin) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | – | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> |
| [Stingray](#stingray) | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | – | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> |
| [OopsPlayer](#oopsplayer) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-unclear" role="img" aria-label="Conditional or indirect evidence" title="Conditional or indirect evidence">?</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | – | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> | <span class="support-mark support-yes" role="img" aria-label="Documented" title="Documented">✓</span> |
| [LiquidFin](#liquidfin) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | – | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> |
| [Nostalgex](#nostalgex) | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | – | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> | <span class="support-mark support-no" role="img" aria-label="Unverified" title="Unverified">–</span> |

## Client notes

### ![](../../images/jellyfinjune/clients/tvos/swiftfin.jpg)Swiftfin
<p class="client-summary">Official Jellyfin companion app and the baseline native tvOS client. Best treated as the reference Jellyfin-first player, with Live TV and recording support but fewer library surfaces than some newer competitors.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> Free.</span>
<span><strong>Version checked:</strong> App Store 1.7.1, released 2026-11-16.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want the official app and a simple movies/TV baseline.
</div>
<div markdown>
**Watch outs:** The episode build did not expose music or personal-video libraries.
</div>
</div>

??? info "Published codec details"
    Swiftfin 1.7.1 defaults to MPV. It can play MKV, VP9, DTS, DTS-HD, TrueHD, ASS and embedded PGS. AVPlayer has a narrower format list. AV1 depends on device capability and is disabled by default on older devices. Both players handle HEVC, AC3, EAC3 and HLG. HDR10+ falls back to HDR10. For Dolby Vision Profile 7.6, MPV requests tone mapping and AVPlayer uses the base layer. With native Dolby Vision in MPV, styled or image subtitles require server burn-in.

Sources: [App Store](https://apps.apple.com/us/app/swiftfin/id1604098728?platform=tv), [Swiftfin 1.7.1 player matrix](https://github.com/jellyfin/Swiftfin/blob/1.7.1/Documentation/players.md)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/infuse.jpg)Infuse
<p class="client-summary">Polished multi-source player focused on broad direct-play compatibility across NAS, cloud, Plex, Emby, Jellyfin, and local libraries. It is an aggregator rather than a Jellyfin-native workflow, so Jellyfin-specific extras are secondary.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> Free download. Pro costs $1.99 monthly, $16.99 yearly or $99.99 for lifetime access.</span>
<span><strong>Version checked:</strong> App Store 8.5.12, released 2026-12-07.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want the strongest published format support and do not mind an aggregator workflow.
</div>
<div markdown>
**Watch outs:** No Quick Connect in the episode; Jellyfin-specific features are not the focus.
</div>
</div>

??? info "Published codec details"
    Infuse lists MKV, HEVC, AV1, VP9, HDR10+, Dolby Vision, ASS/SSA and PGS. Firecore’s release notes also cover HLG and Dolby Vision Profiles 5 and 8. Infuse decodes TrueHD and DTS-HD MA to LPCM. Its Apple TV audio guide specifies E-AC3 for Atmos. A TrueHD Atmos file can play without delivering its height effects.

Sources: [App Store](https://apps.apple.com/us/app/infuse/id1136220934?platform=tv), [Firecore audio guide](https://support.firecore.com/hc/en-us/articles/217735707-Audio-Options-Capabilities), [release notes](https://firecore.com/releases)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/vidhub.jpg)VidHub
<p class="client-summary">Multi-source Apple ecosystem player that can connect directly to Jellyfin, Plex, Emby, SMB/WebDAV/NAS, and several cloud drives. It looks like a legitimate budget Infuse alternative on paper, but it was not tested in the JellyfinJune tvOS episode.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> Free download. VIP lists $1.49 monthly, $9.99 yearly or $25.99 lifetime. Apple TV alone has a $14.99 lifetime option.</span>
<span><strong>Version checked:</strong> App Store 3.0.7, released 2026-12-03.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want a cheaper Infuse-style app for Jellyfin plus SMB/WebDAV/NAS/cloud sources, and you are willing to test before buying lifetime.
</div>
<div markdown>
**Watch outs:** Not tested in the episode; public codec detail is partial, the UI and subtitle/playback path is still changing quickly, and read-only/limited media credentials are the sensible default.
</div>
</div>

??? info "Published codec details"
    VidHub lists MKV, AVI, MP4, MOV, WebM and other containers. The developer documents HDR and Dolby Vision. Release notes mention Atmos passthrough, Dolby Digital Plus labelling and PGS fixes. The listing includes SSA subtitles. The specific video codecs and Dolby Vision profiles are unclear.

Sources: [App Store](https://apps.apple.com/us/app/vidhub-video-library-player/id1659622164?platform=tv), [VidHub docs](https://vidhub.okaapps.com/what-does-vidhub-do/), [Oka Apps product page](https://okaapps.com/product/1659622164)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/neptune.png)Neptune
<p class="client-summary">Neptune uses the Trident player and supports Jellyfin, Emby, Plex and Silo. It includes Seerr integration, profile controls and optional AI search.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> Free download. Pro costs $1.99 monthly, $16.99 yearly or $129.99 for lifetime access.</span>
<span><strong>Version checked:</strong> App Store 1.5.1, released 2026-12-07.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want a polished Jellyfin UI with AI search, Seerr, and profiles.
</div>
<div markdown>
**Watch outs:** TrueHD Atmos is decoded to 7.1. For Atmos height effects, check the E-AC3 audio track and receiver settings.
</div>
</div>

??? info "Published codec details"
    Trident supports MKV, HEVC, VP9 and AV1. Neptune recommends 1080p as the reliable software AV1 target on Apple TV. It documents HDR10+, HLG and Dolby Vision Profiles 5 and 8, plus conversion of single-track Profile 7. Audio options include AC3, E-AC3, TrueHD, DTS and DTS-HD MA. E-AC3 Atmos can pass through to compatible equipment. TrueHD Atmos becomes lossless 7.1 without the object metadata. Styled ASS/SSA and image-based PGS subtitles are supported.

Sources: [App Store](https://apps.apple.com/us/app/neptune-media-player/id6756797773?platform=tv), [Trident codecs](https://docs.neptuneplayer.com/playback/trident-player/codecs), [HDR](https://docs.neptuneplayer.com/playback/trident-player/hdr), [audio](https://docs.neptuneplayer.com/playback/trident-player/audio), [subtitles](https://docs.neptuneplayer.com/playback/trident-player/subtitles)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/zuno.jpg)Zuno
<p class="client-summary">Zuno connects to Plex, Jellyfin, Emby and network shares. The released Apple TV app has its own playback engine, managed profiles and a playback statistics overlay.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> Free download. Standard Pro options include $1.99 monthly, $14.99 yearly and $99.99 lifetime.</span>
<span><strong>Version checked:</strong> App Store 2026.11.6, released 2026-12-01.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want a single player for several servers and a way to check whether a file is playing directly.
</div>
<div markdown>
**Watch outs:** Software decoding and server transcoding are both possible. Check Stats for Nerds to see which path your file uses.
</div>
</div>

??? info "Published codec details"
    The Apple TV guide lists HEVC, AV1, VP9, HDR10+ and Dolby Vision. Zuno can use software decoding when hardware acceleration is unavailable. The format guide lists MKV, AC3, E-AC3 and Atmos, and the subtitle guide covers ASS/SSA and PGS. The Apple TV table leaves specific Dolby Vision profiles and lossless bitstream formats unspecified. A server transcode can drop advanced HDR and immersive audio.

Sources: [App Store](https://apps.apple.com/us/app/zuno-media-player/id6759619793?platform=tv), [Apple TV formats](https://www.docs.zunoplayer.app/reference/apple-tv-formats/), [codec guide](https://www.docs.zunoplayer.app/reference/supported-formats/), [subtitles](https://www.docs.zunoplayer.app/using-zuno/subtitles/)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/jellysee.jpg)JellySee
<p class="client-summary">JellySee combines Jellyfin and Seerr with music, Live TV and picture in picture. Its current Apple TV player can open MKV files on the device.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> $9.99 upfront with optional donations.</span>
<span><strong>Version checked:</strong> App Store 4.2.0, released 2026-12-12.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want Jellyfin, Seerr, music support, PiP, and explicit codec documentation.
</div>
<div markdown>
**Watch outs:** Episode playback was poor on the tested build; personal videos struggled.
</div>
</div>

??? info "Published codec details"
    On-Device Playback now handles MKV, Dolby Vision Profile 7, TrueHD, DTS, styled ASS and PGS on Apple TV. The listing also names HDR10, HLG and VobSub. Release notes describe a FLAC conversion path for TrueHD and DTS-HD MA. The app advertises 7.1.4 rendering on Atmos equipment. The July listing also named HEVC, VP9, HDR10+, AC3 and E-AC3 Atmos, but the current description does not repeat the full list.

Sources: [App Store](https://apps.apple.com/us/app/jellysee/id6748783768?platform=tv)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/jellytv.jpg)JellyTV
<p class="client-summary">Free native Jellyfin app with a modern Apple-style UI, Seerr request management, downloads, and optional JellyTV+ extras. Core playback is free; admin, customization, and integration features sit behind JellyTV+ or separate unlocks.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> Free download. JellyTV+ starts at $2.49 monthly or $17.99 yearly. A lifetime option lists $49.99 and admin tools list $14.99.</span>
<span><strong>Version checked:</strong> App Store 1.3.20, released 2026-11-27.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want a modern Apple-style Jellyfin UI with Seerr requests and optional admin extras.
</div>
<div markdown>
**Watch outs:** An AV1 playback fix mentions fallback routing. Check for transcoding with your own files.
</div>
</div>

??? info "Published codec details"
    The release history describes HEVC and MKV playback, HDR10+ and Dolby Vision Profile 7 remuxing, Profile 8 preservation, HLG and PGS. It mentions TrueHD and DTS playback and local E-AC3 conversion. AV1 fixes include fallback routes. Remuxing can change the container or audio while leaving the video intact.

Sources: [App Store](https://apps.apple.com/us/app/jellytv/id6752357290?platform=tv)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/moonfin.jpg)Moonfin
<p class="client-summary">Fast-moving cross-platform Jellyfin/Emby client with broad library coverage: video, music, books, Live TV/DVR, Seerr, and admin-style tooling. It currently reads like one of the most feature-complete clients for Jellyfin, with some UI roughness in the episode.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> Free.</span>
<span><strong>Version checked:</strong> App Store 3.1.1, released 2026-11-19.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want one of the widest Jellyfin feature sets: video, music, books, Live TV/DVR, Seerr, and admin-style tools.
</div>
<div markdown>
**Watch outs:** The app is moving fast; episode notes found UI roughness despite strong playback controls.
</div>
</div>

??? info "Published codec details"
    Apple TV uses AetherEngine. The project lists MKV, HEVC, VP9, AC3, EAC3, DTS, TrueHD and ASS/SSA. AV1 above 1080p can require an optional software setting. The player converts Dolby Vision Profile 7 to 8.1 in real time. Release notes mention Atmos and multichannel PCM for TrueHD and DTS-HD. The project’s general bitmap subtitle list explicitly mentions desktop, so PGS on tvOS remains unclear.

Sources: [App Store](https://apps.apple.com/us/app/moonfin/id6761283970?platform=tv), [Moonfin playback and codecs](https://github.com/Moonfin-Client/Moonfin-Core/wiki/Playback-and-Codecs)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/senplayer.jpg)SenPlayer
<p class="client-summary">All-in-one media player for local files, NAS/cloud sources, IPTV, Plex/Emby/Jellyfin, and high-end playback formats. Jellyfin is one source among many, and some advanced playback/server features are Pro-gated.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> Free download. Lifetime Pro lists $9.99 for Apple TV or $12.99 for the suite.</span>
<span><strong>Version checked:</strong> App Store 6.3.5, released 2026-12-12.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want Jellyfin alongside local files, NAS/cloud sources, IPTV, and broad published format support.
</div>
<div markdown>
**Watch outs:** Manual setup only in the episode; some advanced playback is Pro-gated.
</div>
</div>

??? info "Published codec details"
    SenPlayer lists MKV, MP4 and MOV. Release notes mention Dolby Vision, Atmos on TV, VP9 decoding, ASS fixes and PGS aspect ratios. Earlier materials named HDR10+ and HLG, but the current listing only specifies HDR broadly. No Dolby Vision profiles are listed.

Sources: [App Store](https://apps.apple.com/us/app/senplayer-media-player/id6443975850)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/plezy.jpg)Plezy
<p class="client-summary">A paid player for Plex, Jellyfin and Emby with profiles, Live TV and playback controls.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> $5.99 upfront with an optional $3.99 supporter purchase.</span>
<span><strong>Version checked:</strong> App Store 2.26.0, released 2026-11-09.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want a paid Plex/Jellyfin client with profiles and no subscription claim in the listing.
</div>
<div markdown>
**Watch outs:** The app distinguishes spatial rendering on tvOS 26 from TrueHD passthrough to a compatible receiver.
</div>
</div>

??? info "Published codec details"
    The listing names HEVC, AV1, VP9, Dolby Vision and ASS/SSA. Release notes cover switching to HDR10+ on Apple TV, HLG fallback, Profile 8 decoding and PGS rendering. They also discuss Dolby Digital and Digital Plus, TrueHD passthrough, DTS and spatial rendering of TrueHD Atmos and DTS:X on tvOS 26. DTS-HD track identification alone does not establish lossless output. MKV was noted in the earlier review.

Sources: [App Store](https://apps.apple.com/us/app/plezy-for-plex-jellyfin/id6754315964?platform=tv)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/reefy.jpg)Reefy
<p class="client-summary">An Apple TV client derived from Swiftfin, with VLC playback and a one-time purchase.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> $1.99 upfront.</span>
<span><strong>Version checked:</strong> App Store 2.1, released 2026-09-30.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want a tvOS-only Swiftfin fork with VLC-based playback.
</div>
<div markdown>
**Watch outs:** The listing does not identify the formats covered by its surround passthrough claim.
</div>
</div>

??? info "Published codec details"
    Reefy uses VLC and advertises surround passthrough with stereo downmix. Its listing does not identify individual codecs or supported output formats. The capabilities of other VLC clients cannot establish what this app enables.

Sources: [App Store](https://apps.apple.com/us/app/reefy-media-player/id6757623550), [GitHub](https://github.com/jmhunter83/reefy)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/techdad.jpg)TechDad Player
<p class="client-summary">Lightweight Jellyfin/Emby/local-file player with a small feature surface and App Store-listed paid unlock tiers. The episode found weak playback and scaling issues, so it needs a careful retest before recommending.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> Free download. Pro lists $0.99 monthly, $6.99 yearly or $13.99 lifetime.</span>
<span><strong>Version checked:</strong> App Store 2.0.0, released 2026-07-16.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want a small, lightweight player and are willing to accept a minimal library model.
</div>
<div markdown>
**Watch outs:** Episode playback was weak, and the library UI did not scale well.
</div>
</div>

??? info "Published codec details"
    The listing names MKV, MP4, HEVC and AV1. Release notes add VP9, Dolby Vision, DTS, DTS-HD MA, TrueHD and multichannel Opus. The July review noted ASS handling. The current listing describes embedded and external subtitles without a full format list.

Sources: [App Store](https://apps.apple.com/us/app/techdad-player/id6756520836)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/streamyfin.jpg)Streamyfin
<p class="client-summary">An open-source Jellyfin client with MPV playback and an optional server plugin. Recent release notes also describe beta music playback.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> Free.</span>
<span><strong>Version checked:</strong> App Store 0.55.2, released 2026-10-09.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You like the open-source Streamyfin ecosystem and server-side settings plugin.
</div>
<div markdown>
**Watch outs:** Navigation was rough in the episode. The shared release notes do not specify every feature available on Apple TV.
</div>
</div>

??? info "Published codec details"
    The project documents MPV through MPVKit. The public listing and README do not give an Apple TV format table. The capabilities of MPV alone cannot establish which streams Streamyfin requests from Jellyfin.

Sources: [App Store](https://apps.apple.com/us/app/streamyfin/id6593660679), [GitHub](https://github.com/streamyfin/streamyfin)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/stingray.jpg)Stingray
<p class="client-summary">Native Jellyfin client that advertises quality, audio, subtitle, and track controls. Public source code gives a partial Jellyfin streaming profile, so its codec picture is clearer than the App Store copy alone.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> Free with an optional $1.49 supporter purchase.</span>
<span><strong>Version checked:</strong> App Store 1.4.0, released 2026-09-23.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want to watch a native Jellyfin app that advertises track and quality controls.
</div>
<div markdown>
**Watch outs:** Login failed in the episode; codec support is inferred from the current public source, not a user-facing compatibility table.
</div>
</div>

??? info "Published codec details"
    The Jellyfin request profile lists HEVC and H.264 in MP4, AC3 and EAC3, with HDR10+ and Dolby Vision range flags depending on device capabilities. These flags describe what the app asks the server for. They do not establish which files or profiles will play directly.

Sources: [App Store](https://apps.apple.com/us/app/stingray-streaming/id6756280505?platform=tv), [GitHub source](https://github.com/benjaminRoberts01375/Stingray/blob/main/Stingray/APIs/APINetwork.swift), [GitHub releases](https://github.com/benjaminRoberts01375/Stingray/releases)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/oopsplayer.jpg)OopsPlayer
<p class="client-summary">Multi-source player covering local files, SMB/WebDAV, cloud, IPTV, Plex, Emby, and Jellyfin. It publishes useful format claims, but Jellyfin felt secondary in the episode and Pro gates several source/playback limits.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> Free download. Pro lists $1.99 monthly, $12.99 yearly or $24.99 lifetime.</span>
<span><strong>Version checked:</strong> App Store 2.6.0, released 2026-12-08.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** Jellyfin is one of several sources you want in a single player.
</div>
<div markdown>
**Watch outs:** Jellyfin felt secondary in the episode; setup was awkward.
</div>
</div>

??? info "Published codec details"
    The Apple TV listing includes MKV, Dolby Vision, ASS/SSA and PGS. Release notes mention a Pro option for Profile 7. Shared Apple release notes also mention Profile 5 and TrueHD. Atmos updates include iOS-specific changes, so the exact Apple TV output remains unclear.

Sources: [App Store](https://apps.apple.com/us/app/oopsplayer-media-player/id6758075545?platform=tv), [shared Apple listing](https://apps.apple.com/us/app/oopsplayer-media-player/id6758075545)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/liquidfin.jpg)LiquidFin
<p class="client-summary">Native Jellyfin app with broad library coverage across video, music, audiobooks, books, Live TV, Jellyseerr, and admin tools. The developer describes an AVPlayer-first path with FFmpeg remuxing for MKV and optional VLCKit, but no full codec table is published.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> Free download. Pro lists $1.99 monthly, $9.99 or $12.99 yearly and $29.99 or $39.99 lifetime.</span>
<span><strong>Version checked:</strong> App Store 1.1.8, released 2026-10-14.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want broad Jellyfin feature coverage: music, books, Live TV, Jellyseerr, and admin tools.
</div>
<div markdown>
**Watch outs:** Codec detail is limited to player/remux strategy rather than named video, audio, HDR, or subtitle format tables.
</div>
</div>

??? info "Published codec details"
    App Store describes native playback but does not publish codec/container support. In the developer Reddit thread, LiquidFin is described as AVPlayer-first with on-device FFmpeg remuxing for non-supported formats such as MKV; the developer also says there is an option to use VLCKit but that path loses features such as Picture-in-Picture and HDR playback.

Sources: [App Store](https://apps.apple.com/us/app/liquidfin/id6755673532?platform=tv), [developer Reddit thread](https://www.reddit.com/r/selfhosted/comments/1s3bpu4/built_a_native_jellyfin_client_for_apple/)
{: .client-source-list }

### ![](../../images/jellyfinjune/clients/tvos/nostalgex.jpg)Nostalgex
<p class="client-summary">Bonus Plex/Jellyfin channel-surfing app rather than a standard client replacement. It turns library items into EPG-style channels, so pricing/version matter but codec support is not the core purchase question.</p>

<div class="client-facts" markdown>
<span><strong>Price:</strong> Free with optional purchases from $4.99 to $12.99.</span>
<span><strong>Version checked:</strong> App Store 1.0.35, released 2026-12-02.</span>
</div>

<div class="client-note-grid" markdown>
<div markdown>
**Good fit:** You want your Plex/Jellyfin library to feel like channel surfing.
</div>
<div markdown>
**Watch outs:** It is not a normal Jellyfin client replacement and is not codec-focused.
</div>
</div>

??? info "Published codec details"
    The release history names Dolby Vision Profile 5 for Jellyfin. It also mentions testing AV1, HEVC and MKV libraries. Some files are remuxed or transcoded by the server, so these references do not establish direct playback.

Sources: [App Store](https://apps.apple.com/us/app/nostalgex/id6762563534?platform=tv)
{: .client-source-list }

### Chromareel

Chromareel is a Jellyfin-focused client for Apple TV and iPhone. Its developer describes a streaming-style library and says the Apple TV app is free.

The developer reports AVKit playback of 4K HDR10, Dolby Vision and Atmos (EAC3) when the file permits direct play; other files may be transcoded by the server. They report no TrueHD or DTS passthrough on tvOS. These claims have not been playback-tested here.

This client is not yet included in the comparison matrices above.

Sources: [App Store](https://apps.apple.com/us/app/chromareel/id6837356606), [developer's issue](https://github.com/ironicbadger/pms-wiki/issues/178)
{: .client-source-list }
