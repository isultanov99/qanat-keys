# Qanat Keys 0.2.0-rc.1

Two Windows layouts for Tatar writing with familiar keyboard bases:

- **TatAltGr:** Russian ЙЦУКЕН + ә ө ү җ ң һ via AltGr.
- **LatAltGr:** US QWERTY + ä ö ü ç ş ğ ñ ı İ via AltGr.

LatAltGr uses **AltGr + I → ı**, **Shift + AltGr + I → İ**. Normal US i/I remain unchanged. No extra typography or dead keys.

Full instructions are included in Tatar Cyrillic, Tatar Latin, Russian and English.

The repository includes a supplied project cover and an offline SVG/HTML key guide. Original source contributions, tooling and documentation use MIT; see `THIRD_PARTY_NOTICES.md` for the exclusions applying to Microsoft components and supplied cover artwork.

## Downloads

- `TatAltGr-windows.zip` — Cyrillic layout.
- `LatAltGr-windows.zip` — Latin layout.
- `SHA256SUMS.txt` — checksums of the two ZIPs.

Extract the entire ZIP, run `setup.exe` inside its folder, and **restart Windows before selecting the layout**. You can install both layouts before restarting.

## Validation and status

The x64 DLL character tables match the KLC sources. LatAltGr's base, Shift and Ctrl layers also match Windows' standard US layout. MSI product names were checked and the two layouts have distinct product codes.

This remains a **release candidate**. LatAltGr installation and input have been confirmed after restarting Windows (`äüöığñşç`). Broader application, Caps Lock and architecture testing remains incomplete. No native ARM64 build or ARM64 testing is included. The project has not applied a code-signing certificate.
