# truckmeasure.rishinkalra.com

Website for **Truck Measure** (iPhone app that measures a truck's height, width and length with the camera): the home
page, two guides, a metres-to-feet height converter, help and the privacy policy. Served by GitHub Pages from `docs/`.

- Edit the words in `tools/build.py`, then run `TM_CONTACT_EMAIL=<support address> python3 tools/build.py`.
  Without `TM_CONTACT_EMAIL` the help and privacy pages point to this repository's GitHub issues instead.
- `tools/make_images.py` makes the icons, phone screens and social card from the app repo's `store/raw/` screens.
- Colours come from the app's `Theme.swift`. System fonts only; no analytics, cookies or tracking, and nothing is
  loaded from other servers.
- The privacy page is the one linked from the App Store. Update `UPDATED` in `tools/build.py` when it changes.

## When Truck Measure is on the App Store

Set `LIVE = True` in `tools/build.py` and rebuild: the "Coming soon" badges become App Store buttons and the pages get
the Smart App Banner. Never use the word "free" in anything that mirrors the store name, subtitle or screenshots.
