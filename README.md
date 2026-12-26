# Qt WebEngine with H.264 for PySide6 (Windows)

Builds Qt WebEngine 6.140.1 (the engine inside PySide6 6.12.1) from Qt's official source with the
`-webengine-proprietary-codecs` option, so a PySide6 browser can play H.264 / AAC video (MP4, HLS).

- Source: `download.qt.io/official_releases/qtwebengine/6.140/6.140.1/src/`, checked against Qt's SHA-256.
- Qt 6.12.1 (MSVC 2022 x64): only the needed modules from Qt's official repository, each archive checked against its `.sha1`.
  GitHub actions pinned by commit.
- Chromium takes longer than one 6-hour job, so the build runs in up to 6 chained stages.
- `probe/swap.py` replaces only files PySide6 already has, after checking every SHA-256.
- `probe/codec_probe.py` fails unless the engine reports H.264 and AAC.

The built engine is kept for 1 day only. H.264 and AAC are covered by patents in many countries: this build is for
personal use on one PC and is not offered for download.

Licence of this recipe: MIT. Qt WebEngine is under LGPL-3.0 / GPL; Chromium has its own licences.
