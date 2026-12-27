## Unofficial development preview — testing only

- AMP `5.27.2b0`: [#3784](https://github.com/alandtse/alexa_media_player/pull/3784), exact [commit 104e7af](https://github.com/danielbrunt57/alexa_media_player/commit/104e7aff3d3ac30259ce3db9a066f26d397b5acd).
- AlexaPy [1.41.0+danielbrunt.20261227.1](https://gitlab.com/danielbrunt/alexapy/-/releases/validation-2026-12-27.1): checksum-pinned manifest requirement, including shared classification (!561), extended RVH metadata (!562), caller-managed HTTP 429 handling (!563) and independent validation changes.
- Account-wide Last Called, Voice Command, Last Active and Activity; persistent adaptive timing; bounded request deadlines.
- Latest AMP Linux CI, pre-commit and HACS/hassfest passed. Live HAOS validation remains pending.

Install via the custom repository (Integration) in Home Assistant Marketplace/HACS, or extract the `alexa_media.zip` contents into `/config/custom_components/alexa_media/`. Back up the existing files first. Restart Core. Keep the existing config entries and avoid concurrent management by upstream and preview repositories. See the repository README for verification and rollback.

Not an official AMP/AlexaPy release. Use only for development and testing.
