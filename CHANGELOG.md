# Changelog

One version for the desktop app and the ESP32 firmware (`VERSION`). Newest first; the release notes for each
version are its section here.

## [0.54.1] - 2026-12-27

### Changed
- The ESP32 version's installer and firmware updates have their own address, `watchgrapher.suspicious-goose.com`. The
  files are the same ones as before; the old address keeps working for devices that haven't updated yet.

## [0.54.0] - 2026-11-29

### Added
- **Standalone ESP32-S3 version** (`esp32/`): measures a watch on the chip and serves the app over its own Wi-Fi to
  a phone or a full-size browser -- live readings, trace, beat waveform, timed runs, six positions, unattended
  power-reserve logs, watches with the full caliber database. Pickups: USB-C microphone (USB Audio Class host), I2S
  MEMS mic, or piezo + I2S ADC; plus a simulated watch.
- **Browser installer** on GitHub Pages (ESP Web Tools, vendored against a pinned hash), with Wi-Fi setup after
  flashing, and over-the-air updates from the device's Settings (hotspot password required).
- **Device sync**: the device finds the desktop app on the same network, pairs once with a code shown on the
  Phone Portal tab, and both collections stay in step (add-only: nothing on the desktop is changed or removed).
  `esp32/tools/merge_device.py` does the same by file.
- Regression suite in `regression/` (project standard): `python3 regression/run.py check` before a pull request is
  ready.

### Fixed
- A 12000 bph watch read as about 12400 bph: its period sat at the end of the search range.
- Noisy captures could report double the beat rate as a valid reading.
- A large beat error on a slow watch missed the standard rate and reported thousands of s/day; the beat rate is now
  snapped from the least-squares fit.
- The rate fit now includes the beat-error term, removing a 3-5 s/day bias at large beat errors.

### Changed
- CI follows the project standard: one workflow, nothing on drafts, slow groups (host DSP tests, firmware build)
  only when their files change, a weekly full run, and `ci-result` as the single required check.
- Releases come only from a merged `VERSION` bump: the firmware, the web installer and the GitHub Release
  (`v<VERSION>`) are published together, so devices only ever see released firmware.

### Security
- The privacy guard also scans lines added in history and rejects images carrying location metadata; it always
  runs from the default branch.
- Secret scanning (gitleaks) on every pull request and over the whole history weekly; CodeQL weekly.
