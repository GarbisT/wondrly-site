# wondrly-site

Static website for the Wondrly kids' learning app: landing page, Privacy Policy and Terms of Use, served with GitHub Pages.

The legal pages are generated from the markdown in the app repo (`docs/legal/`). No trackers, no third-party scripts or fonts.

## Regenerating the legal pages

After editing `docs/legal/*.md` in the app repo, run from this repo's root:

    python3 tools/build-legal.py /path/to/wondrly/docs/legal .

then commit and push.
