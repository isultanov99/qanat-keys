# Included build validation

Recorded on **2026-12-21** for the ZIP files named in `dist/SHA256SUMS.txt`.

| Check | TatAltGr | LatAltGr |
| --- | --- | --- |
| KLC source keys parsed | 50 | 50 |
| Defined characters matched in x64 DLL | 112 | 147 |
| Normal / Shift / Ctrl compared with system US | Not applicable | Passed |
| Extra AltGr keys | Existing six Cyrillic keys | Exactly A O U C S G N I |
| I AltGr outputs | Not applicable | U+0131 ı / U+0130 İ |
| MSI product name | Татарская (ЙЦУКЕН + AltGr) | English (US + Tatar Latin AltGr) |
| Distinct MSI product codes | Yes | Yes |
| ZIP installer files present | Passed | Passed |

The source and compiled x64 tables were checked with `python tools/verify_layouts.py`. The verifier does not install, register or activate the custom layouts.

LatAltGr installation and Latin input have been confirmed after restarting Windows. Reported input: `äüöığñşç`. This confirms the reported lowercase letters on the tested Windows machine; Caps Lock, every uppercase mapping and application-specific shortcuts have not been exhaustively tested. MSKLC validation completed with legacy code-page and redundant Ctrl-entry warnings. x86, IA-64 and WOW64 binaries have not been functionally exercised by the x64 verifier. ARM64 is not included.

This result concerns character tables and package contents. It does not establish behavior in every application, Caps Lock mode, architecture or Windows version.
