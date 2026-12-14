Title: SFTP authentication with FIDO2 security keys, smartcards and Kerberos
Date: 2026-12-06 13:00
Modified: 2026-12-06 13:00
Category: Cyberduck
Categories: Cyberduck
Author: David Kocher
Slug: sftp-security-key-smartcard-authentication
Summary: Cyberduck 9.7 and Mountain Duck 6 log in to SFTP servers with a FIDO2 security key, a key in the Secure Enclave unlocked with Touch ID or a key on a PKCS#11 smartcard, with no SSH agent required, and with the Kerberos ticket of your organization. Servers requiring multiple authentication methods are supported as well.

Keeping a private key in a file on disk is convenient, but the key can be copied. Hardware-backed keys can't: the private key is created on the device and never leaves it. With the upcoming [Cyberduck 9.7](https://cyberduck.io/changelog/) and Mountain Duck 6, SFTP connections can authenticate with a FIDO2 security key and with a key on a PKCS#11 smartcard directly, without first adding the key to an SSH agent. In organizations with a Kerberos realm, you can log in with the ticket you already have, without a password or a key.

## FIDO2 Security Keys and Touch ID

OpenSSH has supported `sk-ecdsa-sha2-nistp256@openssh.com` and `sk-ssh-ed25519@openssh.com` keys since version 8.2. The key file in `~/.ssh` holds only a reference to the credential on the authenticator. Signing a login is delegated to a _security key provider_ library, the equivalent of `SecurityKeyProvider` in `~/.ssh/config`.

-   **Secure Enclave with Touch ID.** On macOS, the library built into the system for keys in the Secure Enclave is used by default. Create an identity with `sc_auth create-ctk-identity`, write the key file with `ssh-keygen -K`, select it in _SSH Private Key_ of the bookmark and confirm the login with _Touch ID_. No additional hardware is needed.
-   **Hardware tokens such as YubiKey.** Set `SecurityKeyProvider` in `~/.ssh/config` to a middleware library for the token on macOS or Linux. You are prompted to touch the key while waiting for the signature and are asked for the PIN for a key created with `-O verify-required`.
-   **SSH agent.** As before, any key added to an SSH agent with `ssh-add` keeps working. This is the option to use on Windows, where loading a middleware library is not supported.

The server must run OpenSSH 8.2 or later.

## PKCS#11 Smartcards

Keys on a smartcard, a PIV, CAC or OpenPGP card or a YubiKey with the PIV application, are read using the PKCS#11 module of the card, the equivalent of `ssh -I`. You enter the PIN of the card once and the card stays unlocked until you quit the application.

-   **macOS.** The [OpenSC](https://github.com/OpenSC/OpenSC) module is bundled and used by default, so a supported card works with no further configuration. Use a different module from the vendor of your card with `PKCS11Provider` in `~/.ssh/config`.
-   **Windows.** Install [OpenSC](https://github.com/OpenSC/OpenSC/releases) (64-bit) and refer to its module, or a module from the vendor of your card, with `PKCS11Provider` in `~/.ssh/config`. Alternatively set the [hidden configuration option](https://docs.cyberduck.io/tutorials/hidden_properties/) `connection.keystore.pkcs11.library.find` to `true` to use OpenSC from its default installation folder.
-   **Limit the keys offered.** Select the public key file of the key on the card in _SSH Private Key_, or use `IdentitiesOnly`, to avoid _Too many authentication failures_ with cards holding several keys. Set `PKCS11Provider none` for hosts where the card should not be used.

The module can also provide a client certificate from the smartcard for mutual TLS with WebDAV and FTP-SSL, as described in [Client Certificate on Smartcard](https://docs.cyberduck.io/protocols/webdav/#client-certificate-on-smartcard). `PKCS11Provider` only applies to SFTP. On Windows, the module for client certificates is enabled with the hidden configuration option instead, and certificates on a smartcard with a driver installed are usually found in the Windows certificate store already.

## Kerberos

Where accounts are managed in a Kerberos realm, such as with Active Directory or FreeIPA, the ticket you obtain when logging in to the realm is presented to the server with the SSH authentication method `gssapi-with-mic`, the equivalent of `ssh -o GSSAPIAuthentication=yes`. There is no password to enter and no key to distribute to the server.

-   **macOS and Linux.** The ticket obtained with `kinit`, with _Ticket Viewer_ or when logging in to a Mac bound to a directory service is used.
-   **Windows.** The ticket of [MIT Kerberos for Windows](https://web.mit.edu/kerberos/dist/) is used when installed. It is kept in memory by MIT Kerberos and is copied to a temporary file for the login, deleted afterwards.
-   **Realm.** The realm of the server is determined from the Kerberos configuration such as `/etc/krb5.conf`, or else assumed to be the realm of your ticket, with the KDC looked up in DNS.
-   **Fallback.** Kerberos is attempted after public key authentication and before the prompt for a password. Without a valid ticket, the login continues with the next method. Servers requiring both a key and a ticket with `AuthenticationMethods publickey,gssapi-with-mic` are supported.

Connect using the fully qualified hostname of the server, matching its service principal such as `host/server.example.com@EXAMPLE.COM`. The server must be configured with `GSSAPIAuthentication yes` and a keytab for its service principal.

Thanks to [@00gavin](https://github.com/00gavin) for contributing Kerberos support in [#18406](https://github.com/iterate-ch/cyberduck/pull/18406).

## Also New

-   **Multiple authentication methods.** Servers requiring more than one method, such as `AuthenticationMethods publickey,password` in `sshd_config`, no longer fail with _Exhausted available authentication methods_. Methods allowed after a partial success are now attempted. See [#15156](https://github.com/iterate-ch/cyberduck/issues/15156).

All of these are tested against OpenSSH running in [disposable containers]({filename}/blog/2026/extended-test-coverage-testcontainers.md).

## Get Started

Follow the step-by-step tutorials:

-   [Public key authentication using a FIDO2 security key](https://docs.cyberduck.io/tutorials/sftp_publickeyauth_securitykey/)
-   [Public key authentication using a PKCS#11 smartcard](https://docs.cyberduck.io/tutorials/sftp_publickeyauth_pkcs11/)
-   [Kerberos authentication](https://docs.cyberduck.io/tutorials/sftp_kerberos/)

The features are available in the current [snapshot builds](https://docs.cyberduck.io/cyberduck/preferences/#Update) for testing. Let us know about any issues on [GitHub](https://github.com/iterate-ch/cyberduck/issues).
