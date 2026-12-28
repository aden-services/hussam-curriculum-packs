# Hussam Curriculum Packs

Remote downloadable learning language packs for **Read with Hussam** and **Write with Hussam**.

Bundled offline languages (always included in both apps): `ar`, `en`, `es`, `fr`, `tr`.

## Layout
- `manifest.json` — Catalog of downloadable language packs (`schemaVersion`, `packs[]` with `sizeBytes`, `sha256`, `requiredEngineVersion`, `normalizationMode`, feature flags).
- `read_helper/<code>.json` — Read Helper curriculum pack (`letters`, `fallbackWords`, `words`, `stories`, `speechRules`, optional `categoryTitles`).
- `write_helper/<code>.json` — Write Helper curriculum pack (`letters`, `fallbackWords`, `words`, `calligraphySentences`, optional `categoryTitles`).
- `meta/<code>.json` — Language metadata used by `tools/build_remote_manifest.py`.
- `tools/build_remote_manifest.py` — Validates packs and regenerates `manifest.json` with SHA-256 checksums.

## CDN URLs
- Primary (jsDelivr): `https://cdn.jsdelivr.net/gh/aden-services/hussam-curriculum-packs@main/manifest.json`
- Fallback (GitHub Raw): `https://raw.githubusercontent.com/aden-services/hussam-curriculum-packs/main/manifest.json`
