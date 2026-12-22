# KeyStone
🔐 Keystone v2.3.1 — Private, Material 3 Expressive Password Vault



https://github.com/user-attachments/assets/a9414244-01b5-4e17-abc9-7e8e2ef4b94b





<p align="center"> <strong>Fast ⚡ • Offline-First 📴 • Material 3 Expressive 🎨 • Zero-Access Privacy 🛡️</strong> </p>

Keystone is a lightweight, modern, cross-platform password and account vault designed to keep your logins, strong passwords, 2FA secrets, and recovery notes cleanly organized on your own device—with zero tracking, zero ads, and zero access to your data.

Built with a crisp Material 3 Expressive interface (inspired by Google Pixel), Keystone delivers buttery-smooth performance across Android, Windows, macOS, Linux, and mobile browsers with no heavy blur or lag.

✨ Key Features

🎨 Material 3 Expressive Design: Clean tonal surfaces, expressive organic hero shapes, rounded squircle tiles, a floating pill dock, and a detached squircle + FAB button.

🖤 Crispy White & True AMOLED Black: Switch effortlessly between Crisp Light mode (default) and true #000000 AMOLED Black, plus 8 Material You accent palettes, 3 font families, and adjustable corner geometry.

👋 Guided First-Launch Onboarding: Fluid welcome flow introducing the privacy promise, custom vault greeting name, optional 4–8 digit PIN lock, and optional Google Sign-In.

🗂️ 55+ Real Brand Logos: Built-in recognizable logos for Google, GitHub, Reddit, Outlook, Microsoft, Xbox, PlayStation, Netflix, Twitch, Spotify, Discord, PayPal, OpenAI, Amazon, Apple ID, Banking, and many more.

🪄 4-Step Account Setup Wizard: Add or edit accounts smoothly step-by-step—pick the app, enter your login, create/generate a strong password, and attach optional 2FA keys or recovery notes.

🔑 Strong Password Generator: Generate cryptographically random passwords (crypto.getRandomValues) from 10–28 characters with live strength scoring (Weak, Good, Strong).

🔐 Customizable PIN Lock: Protect your vault with a hashed 4–8 digit PIN (expressive, circle, or squircle key shapes in compact/standard/large sizes) and optional recovery hint.

☁️ Optional Cross-Device Google Drive Sync: Sign in with your Google account (prompt: 'select_account') to merge and back up your vault across devices using timestamp-based conflict resolution.

💾 Offline JSON Backup & Restore: Export your entire vault as a local .json file or import backups anytime—works 100% offline.

🔄 GitHub Update Checker: Check for newer releases directly from Hamzacreates/KeyStone.

🛡️ Security & Privacy Verification

Keystone is built around a strict local-first, zero-access model. Here is how your safety is verifiable:

100% On-Device Storage (localStorage):

Every account, password, and setting you save is stored strictly inside your own device's local storage.

Keystone has zero backend servers and cannot see, read, log, or transmit your passwords to any developer or third party.

Private Google Drive appDataFolder Only (Optional):

If you choose to connect Google Drive, Keystone only requests the restricted https://www.googleapis.com/auth/drive.appdata scope.

This means backups are saved in a hidden, app-private folder inside your own Google Drive (keystone_vault_backup.json)—Keystone cannot see your other Drive files, photos, or emails.

Cryptographic Password Generation:

Passwords are generated directly on your device using the browser's native Web Crypto API (crypto.getRandomValues), not predictable math functions.

Hashed PIN Lock:

Your PIN is stored as a hash—not plain text—and unlocks only your local session.

Open & Auditable Source Code:

The entire application lives in a single, transparent index.html file hosted publicly on GitHub. Anyone can inspect the code to verify there are no hidden trackers, analytics, or external data leaks.

🚀 Tech & Platform Support

Single-File Architecture: Pure HTML, CSS (Tailwind), and vanilla JavaScript.

Cross-Platform: Works on Android (APK/PWA), iOS (Safari PWA), Windows, macOS, and Linux.

Versioned Releases: Hosted via GitHub Pages (e.g., /v2.3/ subfolders) so each APK build stays stable and isolated without breaking Google Sign-In.

📦 Local Backups & Data Ownership

You own 100% of your data:

Export: Go to Settings → Data & Backup → Export JSON anytime.

Import: Restore and merge your saved accounts on any device via Import JSON.

Wipe: Clear all saved accounts instantly with one tap whenever you want.

<p align="center"> Made with ❤️ by <strong>Hamzacreates</strong> • Version <strong>2.3.1</strong> </p>
