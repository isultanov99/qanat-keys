# Publishing and release maintenance

Repository: **[isultanov99/qanat-keys](https://github.com/isultanov99/qanat-keys)**.

Description: **Tatar Cyrillic and Latin keyboard layouts for Windows — familiar ЙЦУКЕН / US QWERTY with AltGr.**

Suggested topics: `tatar`, `keyboard-layout`, `windows`, `msklc`, `altgr`, `qwerty`, `unicode`.

The public repository uses the `main` branch. The initial publication is a prerelease, **v0.2.0-rc.1**. Latin input after restarting Windows has been confirmed; broader checks below are still useful.

## Before a public release

1. MIT has been selected for original source contributions, tools and documentation. Preserve the exclusions in `THIRD_PARTY_NOTICES.md`; installer infrastructure and supplied cover art are not relicensed under MIT.
2. Keep the initial release marked as a prerelease while testing Caps Lock, uppercase mappings and input in additional applications and architectures. Installation and Latin input after restart have been confirmed.
3. Review all four READMEs, especially Tatar wording and the chosen Latin spelling conventions.

## Update and upload

From the repository directory, with GitHub CLI signed in to an account with repository write access, commit reviewed changes and push them:

```powershell
git push origin main
```

For a new candidate, choose a new version tag, regenerate the ZIP checksums, and create a prerelease with both installer archives. The initial publication command was:

```powershell
gh release create v0.2.0-rc.1 dist/TatAltGr-windows.zip dist/LatAltGr-windows.zip dist/SHA256SUMS.txt --prerelease --title "Qanat Keys 0.2.0-rc.1" --notes-file docs/RELEASE_NOTES.md
```

Do not rerun the initial creation command for an already published tag. Use a new tag for changed installer files so existing downloads and checksums stay stable. Confirm the published asset names and SHA-256 digests after uploading.
