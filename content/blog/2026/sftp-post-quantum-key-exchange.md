Title: Post-Quantum Key Exchange for SFTP Connections
Date: 2026-12-11 10:00
Modified: 2026-12-11 10:00
Category: Cyberduck
Categories: Cyberduck
Author: David Kocher
Slug: sftp-post-quantum-key-exchange
Summary: Cyberduck 9.7 negotiates the hybrid post-quantum key exchange mlkem768x25519-sha256 for SFTP connections, protecting transferred files against attackers who record traffic today to decrypt it with a quantum computer in the future.

Starting with Cyberduck [9.7](https://cyberduck.io/changelog/) and [Mountain Duck](https://mountainduck.io/) 5.4.1, SFTP connections use the hybrid post-quantum key exchange `mlkem768x25519-sha256` with servers that support it. It is enabled by default and requires no configuration.

## Why Post-Quantum Key Exchange?

The key exchange at the start of every SSH connection derives the session keys that encrypt everything sent afterwards, including your login and the files you transfer. The classical algorithms such as `curve25519-sha256` rely on elliptic curve cryptography, which a sufficiently large quantum computer could break.

No such computer exists today. But an attacker can record encrypted traffic now and decrypt it once one does, an attack known as *store now, decrypt later*. Files with a long confidentiality lifetime are at risk today, not only once quantum computers arrive.

## Hybrid by Design

`mlkem768x25519-sha256` combines two algorithms and derives the session keys from both:

-   **ML-KEM-768**, the module-lattice-based key encapsulation mechanism standardized by NIST in [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final), is believed to resist attacks with quantum computers.
-   **X25519**, the elliptic curve Diffie-Hellman exchange also used by `curve25519-sha256`, has been widely deployed and analyzed for years.

An attacker has to break both to recover the session keys. The connection is therefore at least as secure as with the classical key exchange alone, even should a weakness in the newer ML-KEM ever be found.

## Coming Next: sntrup761x25519-sha512

Support for `sntrup761x25519-sha512` will follow in the next update. It is the hybrid of the Streamlined NTRU Prime post-quantum algorithm with X25519 that OpenSSH used by default from version 9.0 until it switched to `mlkem768x25519-sha256` in version 10.0, so it adds post-quantum protection for connections to servers running OpenSSH 9.0 to 9.8.

## Server Support

The key exchange is negotiated automatically when the server offers it:

-   **OpenSSH** supports `mlkem768x25519-sha256` since version 9.9 and uses it by default since version 10.0.
-   **SFTPGo** supports it in recent versions.

Servers without support continue to work as before. Cyberduck falls back to `curve25519-sha256` or another classical key exchange offered by the server. To check whether your server supports it, look at the key exchange negotiated by a recent OpenSSH client:

    ssh -v -o BatchMode=yes user@example.net exit 2>&1 | grep "kex: algorithm"

If the output reads `kex: algorithm: mlkem768x25519-sha256`, Cyberduck will negotiate the post-quantum key exchange as well. On the server, `ssh -Q kex` lists the algorithms supported by the installed OpenSSH version.

## Credits

The key exchange is implemented in [sshj](https://github.com/hierynomus/sshj), the open source SSH library used by Cyberduck and Mountain Duck. Thanks to its maintainers and contributors.

## Get Started

[Download](https://cyberduck.io/download/) Cyberduck 9.7 and connect to your SFTP server. No changes to bookmarks or settings are needed. Refer to the [documentation](https://docs.cyberduck.io/protocols/sftp/) for more about SFTP connections in Cyberduck.
