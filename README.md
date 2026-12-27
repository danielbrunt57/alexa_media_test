# Alexa Media Player – Development Preview

Unofficial testing distribution of [Alexa Media Player](https://github.com/alandtse/alexa_media_player) maintained by Daniel Brunt. It is not an official upstream release, not a second integration, and is intended only for opt-in development and HAOS validation. Development and review continue in the original repositories; this repository distributes selected, versioned source snapshots.

## Current preview

- AMP: `5.27.2b0`, [PR #3784](https://github.com/alandtse/alexa_media_player/pull/3784), [source commit 104e7af](https://github.com/danielbrunt57/alexa_media_player/commit/104e7aff3d3ac30259ce3db9a066f26d397b5acd).
- AlexaPy: [1.41.0+danielbrunt.20261227.1](https://gitlab.com/danielbrunt/alexapy/-/releases/validation-2026-12-27.1), with a checksum-pinned wheel in the AMP manifest.
- Includes account-wide activity acquisition, Last Called, Voice Command, Last Active, Activity, adaptive timing persistence and caller-managed RVH rate limiting. Automated tests passed; live HAOS validation is still pending.
- [SOURCE.json](SOURCE.json) records the precise source and dependency for each snapshot.

## Install via Home Assistant Marketplace / HACS

1. Make a Home Assistant backup and retain a copy of the existing `/config/custom_components/alexa_media` directory outside `custom_components`.
2. In Marketplace (or HACS on older installations), add `https://github.com/danielbrunt57/alexa_media_test` as a custom repository of type **Integration**. Select the development preview and its pre-release if needed.
3. Both the upstream and preview repositories install to the **same** `custom_components/alexa_media` directory. Disable automatic updates from the upstream repository and avoid having both sources manage the files simultaneously. If Marketplace refuses the duplicate, stop and use the manual method below or switch repository management; do not delete the HA integration entry.
4. Download the preview and restart Home Assistant Core (not just reload the integration).
5. The manifest directs HA to download the pinned AlexaPy wheel automatically. Confirm AMP loads and AlexaPy reports the expected preview version; no additional manual library installation should be necessary.

### Manual alternative

Download `alexa_media.zip` from the selected [release](https://github.com/danielbrunt57/alexa_media_test/releases). Extract its contents into a fresh `/config/custom_components/alexa_media/` directory (the ZIP has the integration files at the root), retaining the backup. Restart Core.

### Rollback

Back up the preview if desired. Stop using the preview repository and restore the official AMP files via the prior backup or reinstall the previously installed official version through the Marketplace. Restart Core; the official manifest should reinstall its pinned AlexaPy requirement. Verify the integration and version afterward. Do not delete your existing config entry, entity registry or Amazon account data.

If the direct wheel is unavailable or HA cannot install it, rollback rather than weakening its checksum or changing dependency constraints. This preview is not published to PyPI.

## Development and attribution

The integration source is copied unchanged from the pinned AMP commit. Report upstream feature or code issues at the corresponding PR; report preview packaging problems here. AMP is licensed under Apache-2.0; see [LICENSE](LICENSE). All original credits and source notices are retained. This distribution is independent of the upstream project and is not affiliated with Amazon.

The release workflow is manually triggered after a reviewed source snapshot, version, provenance and release notes are committed to main. It verifies the manifest and provenance, packages the integration files and publishes a prerelease with a SHA-256 checksum.
