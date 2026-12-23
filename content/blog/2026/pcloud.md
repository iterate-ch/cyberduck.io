Title: Connect to pCloud
Date: 2026-12-23 12:00
Modified: 2026-12-23 12:00
Category: Cyberduck
Categories: Cyberduck
Author: David Kocher
Slug: pcloud
Summary: Cyberduck 9.8 adds native support for pCloud. Sign in with your pCloud account in the web browser to browse, transfer and share your files, with no WebDAV access required.

<img src="/2026/12/pCloud-Disk.png" alt="pCloud disk icon" width="128" height="128" />

Cyberduck [9.8](https://cyberduck.io/changelog/) adds native support for *[pCloud](https://www.pcloud.com/)*, a long-standing request in our issue tracker. Until now, you could only connect to pCloud using WebDAV, which is limited to paid plans and requires your account password. The new connection profile uses the pCloud API instead, and you sign in on the pCloud website.

<div class="alert alert-success" role="alert"><strong>Note:</strong> This feature will be available in <a href="https://mountainduck.io/">Mountain Duck</a> 6.</div>

## Connect in Cyberduck

1.  Create a new bookmark and choose *pCloud* in the protocol dropdown. The connection profile is bundled by default.
2.  Choose *Connect* and log in to your pCloud account in your web browser.
3.  Allow access for Cyberduck, and allow the browser to open Cyberduck to complete the login.

You never enter your pCloud password in Cyberduck. Only an access token is saved, and you do not have to log in again unless access is revoked.

## US and EU Data Regions

pCloud keeps each account in either the United States or the European Union, and each region has its own servers. With WebDAV, you had to know your region and choose the matching connection profile. Now the region of your account is detected when you log in and saved in the bookmark.

## What You Can Do

-   **Browse and transfer.** Upload and download files and folders. Interrupted downloads can be resumed.
-   **Organize.** Create, rename, move, copy and delete files and folders.
-   **Share.** Choose *File → Share…* to create a public download link for a file or folder.
-   **Check your storage.** See how much space is used and available in your account.

## Already Using WebDAV?

Existing bookmarks using the WebDAV connection profiles *pCloud Europe (Luxemburg)* and *pCloud Texas (USA)* are not changed. To switch, add a new bookmark with the *pCloud* connection profile.

## Get Started

Thanks to everyone who commented on [#10608](https://github.com/iterate-ch/cyberduck/issues/10608). If you run into problems, please open a ticket on [GitHub](https://github.com/iterate-ch/cyberduck/issues).
