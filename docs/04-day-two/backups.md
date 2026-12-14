---
description: Plan a 3-2-1 backup strategy for your home server and decide what to copy, where to keep it and how to maintain an off-site copy.
---

# Backups

The [3-2-1 backup strategy](https://www.veeam.com/blog/321-backup-rule.html) means keeping three copies of your data on two types of storage, with one copy off site. Count the original as one copy. A mirrored pair of disks still counts as a single copy.

## Implementation

In this example the original files live on a ZFS mirror. If one disk fails, the other can keep the server running. If you accidentally delete a file, the deletion affects both disks.

!!! warning "A mirror protects uptime"
    Keep an independent backup you can restore from. An off-site copy also protects you if a fire or flood destroys the server and the local backup.

Off-site storage options include [zfs.rent](https://zfs.rent), [backblaze](https://backblaze.com), [AWS Glacier](https://aws.amazon.com/s3/storage-classes/glacier/), and so on - do your research and pick which has a good privacy policy, encrypts your data and is affordable (watch out for those retrieval fees!).

While many people use subscription-based services such as Google Drive or DropBox, the author has chosen to use backblaze.com due to its low cost. The author currently has approximately 250GB of data stored in Backblaze's B2 buckets at a cost of $0.005 GB/month, or approximately $1.25 per month. In the event that the worst were to happen and the author's disks were destroyed, it would cost approximately $2.50 to recover all of their most crucial files.

The third copy can be a little tricky. Copy 1 is local. Copy 2 is cloud. Copy 3? Another cloud? That's up to you. Consider asking a family member to host a small low power system that you can replicate to via something like [tailscale](https://tailscale.com) and [restic](https://restic.net/) (configured via [autorestic](https://autorestic.vercel.app)).

## Tools

It's a good idea to use a different technology for each layer. For example use ZFS replication for both copy 2 and copy 3 leaves you susceptible to issues with that specific tooling causing all backups to fail. Therefore a sane approach is to use ZFS replication for copy 2 and something like restic for copy 3. That means you have a block level copy (ZFS send) and a file level copy (restic). Two completely different, unrelated technologies.

If using ZFS as the primary data store see tools like [Sanoid](https://github.com/jimsalterjrs/sanoid) are invaluable for replicating data automatically.

Restic supports replicating to S3. Hosting your own Minio S3 API compatible object storage server is very straightforward and cost effective on a remote system.

## Testing

Backups are no good if you can't restore from them. Make sure you test your backups regularly, especially after any changes to your strategy. This ensures that in event of an emergency, you can restore from any and all of your copies. There's nothing worse than losing something, going to your backup, and finding that it was corrupt or otherwise improperly stored.

!!! warning
    It's a good idea to have a reminder every few months to test these backups. Pick a random file or two and attempt to restore it. Did it work?

For more information, check out Episode 20 of the Self-Hosted podcast, where Chris and Alex discuss these tools in more depth.

<p align="center">
<iframe loading="lazy" title="Backups podcast episode" src="https://player.fireside.fm/v2/dUlrHQih+pywvrsnF?theme=dark" width="740" height="200" frameborder="0" scrolling="no"></iframe>
</p>
