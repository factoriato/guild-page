# Guild website

The website for [Guild](https://factoriato.com/guild/), the open-source game backend, analytics and A/B testing suite for Unity and Godot. It's plain HTML and CSS with no build step, served at `factoriato.com/guild/` from GitHub Pages.

This repository is published automatically from Guild's main repository. Please open issues in [guild-server](https://github.com/factoriato/guild-server/issues).

- `tools/build.py` keeps the shared header, footer and icons in sync across pages (`--check` verifies).
- Screenshots in `assets/screens/` are taken from a real Guild console with fictional demo data.

The code is licensed under the AGPL-3.0 (see `LICENSE`). The Guild names and logos aren't covered by that licence; see `TRADEMARKS.md`.
