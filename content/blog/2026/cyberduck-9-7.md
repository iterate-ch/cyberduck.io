Title: Cyberduck 9.7: Touch ID, security keys and smartcards for SFTP
Date: 2026-12-17 10:00
Modified: 2026-12-17 10:00
Category: Cyberduck
Categories: Cyberduck
Author: David Kocher
Slug: cyberduck-9-7
Summary: Cyberduck 9.7 lets you log in to SFTP servers with a key in the Secure Enclave unlocked with Touch ID, a FIDO2 security key or a smartcard, adds Kerberos authentication and post-quantum key exchange, starts transfers sooner and fixes more bugs than any release before.

Cyberduck [9.7](https://cyberduck.io/changelog/) is about keeping private keys where they belong: on hardware that never hands them out. You can now log in to SFTP servers with a key in the Secure Enclave of your Mac unlocked with *Touch ID*, a FIDO2 security key such as a *YubiKey*, or a smartcard. There are also faster transfers and improvements for many protocols. And with 54 bug fixes, Cyberduck 9.7 fixes more bugs than any release before.

## Hardware-Backed Authentication

Read more in [Log in to SFTP servers with security keys and smartcards](https://blog.cyberduck.io/2026/12/06/sftp-security-key-smartcard-authentication/).

### Touch ID and FIDO2 Security Keys (SFTP)

Keys of type `sk-ecdsa-sha2-nistp256@openssh.com` and `sk-ssh-ed25519@openssh.com`, created with `ssh-keygen -t ecdsa-sk` or `ssh-keygen -t ed25519-sk`, are now supported. The private key is generated on the authenticator and cannot be extracted. The key file in `~/.ssh` only holds a reference to it. To log in, you place your finger on *Touch ID* or touch the security key.

On macOS, keys in the Secure Enclave work without further configuration. On Windows and Linux, add the key to an SSH agent. The server must run OpenSSH 8.2 or later. Follow the [step-by-step instructions](https://docs.cyberduck.io/tutorials/sftp_publickeyauth_securitykey/) to create a key and connect with it.

<div class="alert alert-success" role="alert"><strong>Note:</strong> This feature will be available in <a href="https://mountainduck.io/">Mountain Duck</a> 6.</div>

### Smartcards and PKCS#11 Tokens (SFTP, WebDAV, FTP-SSL)

Private keys on a smartcard or a hardware token with the *PIV* application are read with the *PKCS#11* module of the card, the equivalent of `ssh -I`. Every key on the card that has a matching certificate is offered to the server, and you are prompted for the PIN when the card requires it. On macOS, the bundled *OpenSC* module finds supported cards with no setup. On Windows, install the module for your card and set its path in a [hidden configuration option](https://docs.cyberduck.io/tutorials/hidden_properties/).

The same module is used to read client certificates for mutual TLS from a smartcard when connecting with WebDAV or FTP-SSL. See [Smartcard (PKCS#11) Authentication](https://docs.cyberduck.io/protocols/sftp/#smartcard-pkcs11-authentication) and the [tutorial](https://docs.cyberduck.io/tutorials/sftp_publickeyauth_pkcs11/).

### Kerberos (SFTP)

Authentication with `gssapi-with-mic` using a *Kerberos* ticket is supported. Get a ticket with `kinit` or *Ticket Viewer*, or log in to a Mac bound to a directory service, and connect without entering a password. When the server belongs to a different realm than your ticket, set the realm in the bookmark. See the [tutorial](https://docs.cyberduck.io/tutorials/sftp_kerberos/).

### Post-Quantum Key Exchange (SFTP)

When the server supports it, the hybrid key exchange `mlkem768x25519-sha256` is preferred. It combines ML-KEM-768 with X25519 and protects recorded sessions from being decrypted by future quantum computers. It is the default in OpenSSH 10. Read more in [Post-quantum key exchange for SFTP](https://blog.cyberduck.io/2026/12/11/sftp-post-quantum-key-exchange/).

## Faster Transfers

-   **Transfers start sooner.** Downloads of folders no longer wait in the *Prepare…* status until the whole folder tree is listed. Files are transferred while subfolders are still being listed on separate connections. Read more in [Faster downloads of folders with many files](https://blog.cyberduck.io/2026/12/14/transfer-files-while-listing-folders/).
-   **Chunked uploads for Nextcloud.** Large files are uploaded in chunks, which avoids hitting upload size limits of the server or a proxy in front of it.
-   **Resumable uploads for SMB and SabreDAV.** Interrupted uploads continue where they left off. For SabreDAV this uses partial updates with `PATCH`.
-   **Fewer round trips.** `Expect: 100-continue` is only sent for uploads of 1 MiB or more with S3 and WebDAV. Overwriting a file with WebDAV, Google Drive, Nextcloud or ownCloud no longer needs an extra metadata request.
-   **Recursive delete for FTP.** Folders are deleted with `SITE RMDIR` in a single command when the server supports it.

## Protocol Improvements

-   **S3.** Uploads use the SSE-KMS key from the default encryption configuration of the bucket.
-   **Files.com.** Pairing keys are replaced with OAuth authentication.
-   **OneDrive and SharePoint.** The username is passed to the OAuth login page, so you do not have to enter it again. The modification date is set when uploading large files.
-   **OpenStack Swift.** Services with one container per user in a shared account are supported.
-   **SFTP.** Tokens such as `%h` and `%p` in `HostName` and `ProxyCommand` from `~/.ssh/config` are expanded.
-   **Windows.** Bonjour is replaced with the native DNS-SD service discovery of Windows. You no longer need to install Bonjour to find servers on your local network.

Support for Joyent Triton Object Storage (Manta) and the discontinued hubiC service by OVH is removed.

## Other Improvements

-   On macOS, drag files from the browser to other apps such as *Mail* to attach them.
-   Edit notes for bookmarks in a text view.
-   54 bug fixes, more than in any release before. Among others, they fix crashes on macOS and Windows, native memory growth on macOS, cleanup of previous versions when uploading with versioning enabled, Cryptomator vaults with large folders, SFTP login with keyboard-interactive prompts and partial authentication success, and SMB connections after a network change.

## Download

Cyberduck 9.7 is available for [download](https://cyberduck.io/download/) for macOS and Windows, and as an update in the application. Refer to the [changelog](https://cyberduck.io/changelog/) for the complete list of changes.
