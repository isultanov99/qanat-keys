# License scope and third-party notices

## Original Qanat Keys material — MIT

The root [LICENSE](LICENSE) applies to the project's copyrightable original contributions to the KLC layout sources, Python/HTML tooling, generated keymap SVG diagrams, and Markdown documentation. It does not assert exclusive rights over standard keyboard arrangements, Unicode characters or other pre-existing material.

## Microsoft tools and generated distribution packages

The layouts are built with **Microsoft Keyboard Layout Creator 1.4 (MSKLC)**, a proprietary Microsoft tool. MSKLC is a build-time dependency; the MSKLC application, compiler, SDK headers and libraries are not included in this repository.

The installer ZIPs in `dist/` are **mixed-origin distribution packages**, not packages licensed wholly under MIT. They contain the project layout DLLs plus MSKLC-generated installer infrastructure. In particular, `setup.exe` identifies itself as **Keyboard Layout Creator Bootstrap**, copyright © 2007 Microsoft Corporation. The project MIT grant does not relicense Microsoft-owned code, installer templates, runtime portions, or any other third-party components. Existing third-party notices and applicable upstream terms remain in force.

The installed MSKLC 1.4 `license.rtf` was reviewed. It licenses the tool separately and includes a restriction on using it solely to repackage a Microsoft-provided keyboard layout as a standalone commercial product sold for a fee. Do not interpret the project's MIT license as removing that upstream restriction or as an independent redistribution grant for Microsoft components. The official product description expressly supports packaging resulting layouts for deployment and installation, but is not a substitute for the applicable license terms.

References: [official MSKLC download and product description](https://www.microsoft.com/en-us/download/details.aspx?id=102134); the `license.rtf` accompanying the installed MSKLC distribution. Obtain the build tool separately from Microsoft and review its terms for your use.

## Supplied cover artwork

`assets/qanat-banner.png` was supplied as project branding. It is **excluded from the MIT grant**; this repository grants no separate reuse license for that supplied artwork. The code-generated explanatory keymap diagrams are covered by MIT.

The cover depicts third-party products and marks, including GitHub, Microsoft/Windows, Logitech/Logi/MX Keys and Apple/iMac/macOS. Rights in those marks and product imagery are not granted by the project's software license. The cover is a conceptual illustration, not a keyboard product offered by this project. No affiliation or endorsement is claimed.

## Dependencies and references

The verification script uses Python's standard library and Windows APIs; it bundles no third-party Python packages. Python and Windows are obtained separately under their own licenses. Documentation links are references and do not incorporate the linked software or documentation into this project's MIT grant.

MIT text reference: [Open Source Initiative](https://opensource.org/license/mit).
