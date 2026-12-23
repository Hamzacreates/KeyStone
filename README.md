# KeyStone

Offline-first Android password manager and account recovery hub built with Material 3 Expressive styling, local vault storage, and a floating pill dock.

- [Overview](#overview)
- [How It Works](#how-it-works)
- [Upcoming in v2.6.0](#upcoming-in-v260)
- [Links & Downloads](#links--downloads)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)

## Overview

KeyStone pairs Material 3 Expressive UI—including a floating pill bottom navigation dock—with local-first vault storage and an account recovery hub. Core credentials remain accessible offline on your device alongside optional Google Sign-In.

## How It Works

1. **Unlock:** Authenticate into the vault (expanding to biometric login plus a master passcode in `v2.6.0`).
2. **Local Decrypt:** Credentials and recovery notes are decrypted on-device rather than round-tripping in plaintext.
3. **Organize:** Browse, search, and recover accounts through the floating pill dock.
4. **Migrate:** Export and import vault data so you are not locked into one manager.

## Upcoming in v2.6.0

Currently in active development:

- **Biometric Login:** Fingerprint and face unlock gated by session rules.
- **Master Passcode:** Extra verification layer for exports, recovery actions, and sensitive edits.
- **End-to-End Encryption (E2EE):** Client-side encryption for data at rest and during sync/transfer.
- **Cross-Manager Export & Import:** Move vaults to and from **KeePass**, **Bitwarden**, and standard export formats.

## Links & Downloads

- **Repository:** https://github.com/Hamzacreates/KeyStone (source code and project files)
- **Releases & APKs:** https://github.com/Hamzacreates/KeyStone/releases (tagged builds and changelogs)
- **Issues:** https://github.com/Hamzacreates/KeyStone/issues (bug reports and feature requests)
- **Pull Requests:** https://github.com/Hamzacreates/KeyStone/pulls (active changes and contributions)
- **Orion Store:** Pending listing approval (add the store URL once published)

## Roadmap

- [x] Material 3 Expressive UI and floating pill dock
- [x] Offline-capable local vault and account recovery hub
- [ ] **v2.6.0:** Biometric login and master passcode
- [ ] **v2.6.0:** End-to-end encryption
- [ ] **v2.6.0:** KeePass and Bitwarden export/import

## Contributing

Open an issue at https://github.com/Hamzacreates/KeyStone/issues before submitting major changes, then send a pull request.

## License

Check the repository root at https://github.com/Hamzacreates/KeyStone for your `LICENSE` file once committed.

<p align="center"> Made with ❤️ by <strong>Hamzacreates</strong> • Version <strong>2.3.1</strong> </p>
