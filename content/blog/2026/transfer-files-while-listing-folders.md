Title: Faster downloads of folders with many files
Date: 2026-12-14 11:00
Modified: 2026-12-14 11:00
Category: Cyberduck
Categories: Cyberduck
Author: David Kocher
Slug: transfer-files-while-listing-folders
Summary: Downloads of folders with many files no longer wait in the Prepare… status. Cyberduck 9.7 transfers files while folders are still being listed, and lists folders on separate connections.

Downloading a folder with thousands of files used to begin with a long wait. Before the first byte was transferred, Cyberduck listed every folder in the tree and read the attributes of every file. For large trees on S3 or slow SFTP servers, the transfer could stay in the *Prepare…* status for minutes or even hours. Starting with Cyberduck [9.7](https://cyberduck.io/changelog/), files are transferred while folders are still being listed.

## How It Works

Only the files and folders you select are prepared up front. Each file found while listing a folder is transferred right away, and each subfolder is created locally and then listed on its own. Folders are listed on separate connections, so listing runs ahead of the files being transferred and connections for transfers are kept busy. With the default of 5 connections, 4 connections transfer files and 1 connection lists folders.

The total size of the transfer grows as more files are found. Until listing completes, the progress bar is shown as indeterminate and the remaining time is not displayed.

## What to Expect

The first files arrive as soon as the first folder is listed instead of after the whole folder tree is listed. In our tests downloading 6,488 files in 1,809 folders from a WebDAV server, the download completed in 50 seconds instead of 165 seconds with the default of 5 connections. With 20 connections, the same download completed in 18 seconds.

Part of the gain applies to all downloads on macOS. Setting the quarantine and download source attributes on downloaded files no longer blocks other downloads from completing, which makes a large difference for many small files.

## Enabled by Default for Downloads

Transferring files while listing folders is enabled by default for downloads. You can also enable it for uploads. Both options are in *Preferences → Transfers → General*.

![Transfer files while listing folders option in Preferences → Transfers → General](/2026/12/Transfers-while-listing-folders-Preferences.png)

Synchronize, copy and move transfers always list the complete folder tree before transferring, as they need to compare all files first.

## Get Started

Thanks to everyone who reported and commented on [#11614](https://github.com/iterate-ch/cyberduck/issues/11614). See the [documentation](https://docs.cyberduck.io/cyberduck/transfer/#transfer-files-while-listing-folders) for more transfer options.
