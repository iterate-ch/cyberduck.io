Title: Start downloading large folders without waiting
Date: 2026-12-14 11:00
Modified: 2026-12-14 11:00
Category: Cyberduck
Categories: Cyberduck
Author: David Kocher
Slug: transfer-files-while-listing-folders
Summary: Downloads of folders with many files no longer need to wait in the Prepare… status. With a new option in Cyberduck 9.7, files are transferred while folders are still being listed.

Downloading a folder with thousands of files used to begin with a long wait. Before the first byte was transferred, Cyberduck listed every folder in the tree and read the attributes of every file. For large trees on S3 or slow SFTP servers, the transfer could stay in the *Prepare…* status for minutes or even hours. With a new option in Cyberduck [9.7](https://cyberduck.io/changelog/), files are transferred while folders are still being listed.

## How It Works

Only the files and folders you select are prepared up front. Each file found while listing a folder is transferred right away, and each subfolder is created locally and then listed on its own. Transfers take priority over listing, so files flow as soon as they are found, starting with the shallowest folders first.

The total size of the transfer grows as more files are found. Until listing completes, the progress bar is shown as indeterminate and the remaining time is not displayed.

## What to Expect

The first files arrive as soon as the first folder is listed instead of after the whole folder tree is listed. The total time of the transfer stays about the same, as the same folders are listed and the same files are transferred using the same connections. The difference is most noticeable for folders that take long to list, such as trees with hundreds of thousands of files or many folders on servers with high latency.

## Enable in Preferences

Transferring files while listing folders is disabled by default. Enable it with *Transfer files while listing folders* in the *Downloads* and *Uploads* sections of *Preferences → Transfers → General*.

![Transfer files while listing folders option in Preferences → Transfers → General](/2026/12/Transfers-while-listing-folders-Preferences.png)

Synchronize, copy and move transfers always list the complete folder tree before transferring, as they need to compare all files first.

## Get Started

Thanks to everyone who reported and commented on [#11614](https://github.com/iterate-ch/cyberduck/issues/11614). See the [documentation](https://docs.cyberduck.io/cyberduck/transfer/#transfer-files-while-listing-folders) for more transfer options.
