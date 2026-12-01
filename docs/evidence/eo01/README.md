# WP08 — evidence preservation triage

GitHub run-artifact metadata inspected 2026-12-01; four archives are not expired. [Inventory](artifact-inventory.json). The digest is GitHub-reported ZIP SHA256, not independently downloaded bytes. Inventory is not exhaustive; locate upstream studio archives with their source owner.

## Immediate operator procedure
1. Open each run's artifact URL: https://github.com/Hybrismannen/Gama/actions/runs/<run>/artifacts/<id>. Download original ZIP to access-controlled local staging before expiry.
2. Compare `shasum -a 256 <archive.zip>` with inventory; retain original bytes. Inspect archive safely without executing contents or extracting unsafe paths.
3. Review rights, classification and approved destination with owner. No private artifacts in public Git.
4. Use only separately authorized storage route, record original filename, SHA256, byte length, source/run/commit, retrieval time, rights and destination identity. Re-download and compare bytes; record receipt and restore test.
5. Preserve failed run and associated logs too. Do not mark complete merely because metadata was committed.

FFOS storage reference: https://github.com/Motherpher/FFOS/blob/e166a24ad61195cadd5838415d4b52da324b86fc/docs/architecture/GOOGLE-DRIVE-CLOUD-STORAGE-v1.md. Its documented live acceptance is HOLD, and its allowlist is not a general ZIP archival grant. No credentials, folder IDs or transfers are committed here. Connector supports metadata, not binary archive retrieval in this execution. WP08 remains HOLD for actual custody.
