Title: Mountain Duck 5.5
Date: 2026-12-17 14:00
Modified: 2026-12-17 14:00
Category: Mountain Duck
Categories: Mountain Duck
Author: David Kocher
Slug: mountain-duck-5-5
Summary: Mountain Duck 5.5 adds chunked uploads for Nextcloud, faster streaming of large files in Integrated connect mode on macOS, resumable uploads for SMB and token expansion in ssh_config. With fixes for SFTP, SMB, WebDAV and Cryptomator vaults among others, it contains more bug fixes than any Mountain Duck release before.

[Mountain Duck 5.5](https://mountainduck.io/) is available as a free update for all users of Mountain Duck 5. It adds chunked uploads for Nextcloud, faster streaming of large files in *Integrated* connect mode on macOS and resumable uploads for SMB, and comes with a long list of reliability fixes across protocols. With 31 bug fixes, it is the release with the most bug fixes in the history of Mountain Duck.

## Faster Streaming in Integrated Connect Mode

When an application reads a file that is not yet available locally in *[Integrated](https://docs.mountainduck.io/mountainduck/connect/integrated/)* connect mode on macOS, Mountain Duck now reads ahead in partial content fetches. Playing back a video or audio file, or opening a large file that is read sequentially, no longer waits for a new request to the server for every block requested by the application.

A number of fixes make *Integrated* connect mode more dependable:

-   The disk no longer stays disconnected after macOS ends the idle File Provider extension.
-   *Retry* in the context menu resubmits failed operations again (macOS).
-   A file changed on the server no longer keeps its previous content truncated or padded to the new size (Windows).
-   Files with decomposed Unicode (NFD) names are uploaded (Windows).
-   Updated files are downloaded on refresh in *File Explorer* (Windows).
-   Changes on the server are no longer missed after a skipped folder listing, also in *Smart Synchronization* connect mode.

## Nextcloud

Uploads to [Nextcloud](https://docs.mountainduck.io/protocols/webdav/nextcloud/) now use [chunked file upload](https://trac.cyberduck.io/ticket/10925). Large files are transferred in segments and assembled on the server, which avoids request size limits of reverse proxies and web servers in front of Nextcloud. Listing [previous versions](https://docs.mountainduck.io/mountainduck/versions/) of a file now also works when logging in with an email address, and downloading the current version listed among the versions no longer fails.

## SFTP

-   Tokens such as `%h`, `%p` and `%r` in `HostName` and `ProxyCommand` from `ssh_config` are expanded. See [#9821](https://trac.cyberduck.io/ticket/9821).
-   Servers requiring multiple authentication methods, such as a public key followed by a password or one-time code, are supported with partial success of public key authentication. See [#15156](https://trac.cyberduck.io/ticket/15156).
-   All keyboard-interactive prompts sent by the server are offered. See [#17511](https://trac.cyberduck.io/ticket/17511).
-   You are prompted again for the passphrase of a private key when decryption fails. See [#17446](https://trac.cyberduck.io/ticket/17446).
-   Connections no longer fail with *Application disconnected* when a heartbeat is sent before authentication completes. See [#18700](https://trac.cyberduck.io/ticket/18700).

## SMB

Interrupted uploads to [SMB](https://docs.mountainduck.io/protocols/smb/) shares are resumed. Stale connections after a network change are retried or closed, and directory listings with directory leases in Samba 4.22 and later are no longer stale or failing.

## Amazon S3

When a bucket has default encryption with an AWS KMS key configured, uploads now use that SSE-KMS key. See [#11583](https://trac.cyberduck.io/ticket/11583).

## Microsoft OneDrive and SharePoint

The username of the bookmark is passed as a login hint when authorizing with Microsoft, so you no longer have to enter your account again in the browser. See [#18662](https://trac.cyberduck.io/ticket/18662). The modification date is set as part of the upload session. See [#17409](https://trac.cyberduck.io/ticket/17409).

## Cryptomator

-   Renaming a vault no longer decrypts all files first. See [#10131](https://trac.cyberduck.io/ticket/10131).
-   Encrypted filenames no longer appear in directory listings spanning more than one page. See [#15118](https://trac.cyberduck.io/ticket/15118).
-   Directories created by an aborted upload can be deleted. See [#17262](https://trac.cyberduck.io/ticket/17262).

## More Improvements

-   Recursive delete of folders with `SITE RMDIR` for FTP servers supporting it. See [#18747](https://trac.cyberduck.io/ticket/18747).
-   Support for OpenStack Swift services with one container per user in a shared account.
-   Fixed native memory growth on macOS. See [#18804](https://trac.cyberduck.io/ticket/18804).
-   Fixed a delayed shutdown when quitting the application. See [#16458](https://trac.cyberduck.io/ticket/16458).
-   Cleanup of previous versions no longer deletes versions of other files with the same name prefix. See [#18832](https://trac.cyberduck.io/ticket/18832).
-   Support for Joyent Triton Object Storage (Manta) and the discontinued hubiC service by OVH is removed. See [#18821](https://trac.cyberduck.io/ticket/18821).

Refer to the [changelog](https://mountainduck.io/changelog/) for the complete list of changes. Thank you for your continued support!
