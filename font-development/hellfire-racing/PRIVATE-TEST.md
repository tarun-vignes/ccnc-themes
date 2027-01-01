# Hellfire Racing: prototype review and private test

This is an unfinished prototype. The uppercase and numerals use the supplied specimen geometry, lowercase is traced from the supplied image and smoothed, and punctuation is being independently drawn. Review `PROVENANCE.md` before any distribution; no licence has been applied. The project has not been tested in ccNC or on a head unit.

The checked-out ccNC Settings source contains an optional **Font from USB** flow under **Settings > Screen Theme > Font**. Its availability in your installed ccNC version has not been verified. Where present, it looks for `.ttf` or `.otf` files in a `ccNC Fonts` folder or at the root of a USB stick, lets the owner choose one, and presents a comparison before use. This is a private test path, not a theme package. Do not assume it exists on an older release. To revert, select **ccNC** on the same Font page; the source also offers **Remove Font**.

For a parked private test, copy `HellfireRacing-Prototype.ttf` into `ccNC Fonts` on a USB stick, use the Font from USB flow only if available, review its built-in comparison, and check the clock, dates, weather, navigation and long labels. Use the revert option if anything is difficult to read. The prototype only covers printable ASCII and the degree sign; behavior for other scripts and accented characters has not been verified.

`check_font.py` checks basic files, coverage, glyph bounds, tabular digits and TTF/OTF consistency; `check_kerning.py` exercises three kerning pairs; `check_layout.py` estimates a few welcome-card widths. These are not the official Android comparison, exhaustive typeface validation, or evidence of on-car compatibility.
