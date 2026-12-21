# Qanat Keys

[Татарча](README.tt-Cyrl.md) · [Tatarça](README.tt-Latn.md) · [Русский](README.ru.md) · [English](README.md)

<p align="center"><img src="assets/qanat-banner.png" alt="Qanat Keys — Tatar keyboard layouts for Windows" width="100%"></p>

**Tatar letters, one AltGr away.** Two keyboard layouts for Windows.

*Qanat* means “wing” in Tatar. Keep your familiar keyboard and add the letters you need.

## Choose a layout

| Package | Base | Extra letters | Windows language |
| --- | --- | --- | --- |
| **TatAltGr** | Russian ЙЦУКЕН | ә ө ү җ ң һ | Tatar |
| **LatAltGr** | English US QWERTY | ä ö ü ç ş ğ ñ ı İ | English (United States) |

Install either layout or both. **AltGr** means the **right Alt** key. Each combination inserts its character immediately; there are no dead keys.

## Visual key guide

Both layouts at a glance. White labels are the ordinary US/Russian key legends; teal is Tatar Cyrillic and gold is Tatar Latin. The diagram shows **Shift + AltGr**, with Caps Lock off.

![Qanat Keys — Shift + AltGr](assets/keymap.svg)

[Open the interactive HTML guide](docs/keymap.html) locally to switch between AltGr and Shift + AltGr. GitHub displays the SVG here; it does not run the HTML page inside the README.

## Tatar Cyrillic · TatAltGr

| Key | AltGr | Shift + AltGr |
| :---: | :---: | :---: |
| У / E | ү | Ү |
| Н / Y | ң | Ң |
| Х / [ | һ | Һ |
| А / F | ә | Ә |
| О / J | ө | Ө |
| Ж / ; | җ | Җ |

## Tatar Latin · LatAltGr

Normal US QWERTY typing and its Shift layer are preserved. Only the additional AltGr letters below are assigned; there is no added typography layer.

| US key | AltGr | Shift + AltGr |
| :---: | :---: | :---: |
| A | ä | Ä |
| O | ö | Ö |
| U | ü | Ü |
| C | ç | Ç |
| S | ş | Ş |
| G | ğ | Ğ |
| N | ñ | Ñ |
| I | ı | İ |

**The I key:** ordinary **I → i**, **Shift + I → I**, **AltGr + I → ı**, **Shift + AltGr + I → İ**. The alphabet distinguishes **i/İ** (dotted) and **ı/I** (dotless). The two AltGr outputs deliberately supply the two characters missing from US QWERTY; they are not a lowercase/uppercase pair. The table assumes Caps Lock is off.

## Install

1. Download the ZIP for the layout you want: [TatAltGr-windows.zip](dist/TatAltGr-windows.zip) · [LatAltGr-windows.zip](dist/LatAltGr-windows.zip).
2. Extract the **entire** ZIP. Keep `setup.exe`, the MSI files and architecture subfolders together.
3. Run `setup.exe` inside `TatAltGr` or `LatAltGr`. Windows may ask for administrator approval.
4. **Restart Windows after installation, before selecting the new layout.** If installing both, install both packages and then restart once.
5. Select the layout with **Win + Space**. If it is missing, check **Settings → Time & language → Language & region → Language options → Keyboards** under the language in the table above. Labels vary by Windows version.

Test in a Unicode editor such as Notepad: TatAltGr **AltGr + F → ә**; LatAltGr **AltGr + A → ä**, **AltGr + I → ı**, **Shift + AltGr + I → İ**.

## Update or remove

Before installing a replacement of the **same** layout, remove the old package in Windows **Installed apps**, restart, install the new version and restart again. TatAltGr and LatAltGr are separate products and can coexist. To uninstall, remove the package and its keyboard entry if still listed, then restart.

## Compatibility and troubleshooting

- MSKLC-generated packages contain x86, x64, legacy IA-64 and WOW64 DLLs. There is **no native ARM64 build**; ARM64 has not been tested.
- These letters require Unicode support. Old non-Unicode applications may not display them correctly. Apps can also intercept AltGr shortcuts.
- This layout provides a Tatar Latin character set; it does not transliterate text or claim to define an official Latin spelling standard.

## Source and build

Both [KLC sources](src) are included. See [BUILD.md](docs/BUILD.md) for MSKLC build and verification steps. See [CHANGELOG.md](CHANGELOG.md) for changes.

## License

Layout sources, tools and documentation: **[MIT](LICENSE)**. Microsoft installer components and supplied cover artwork are excluded; see [license scope and third-party notices](THIRD_PARTY_NOTICES.md).
