# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Versions have three numbers, `MAJOR.MINOR.PATCH` (e.g. `1.0.0`, `1.1.0`, `1.1.2`):

- **MAJOR** increases for incompatible or breaking changes. MINOR and PATCH reset to 0.
- **MINOR** increases for a release that adds functionality in a backward-compatible way. PATCH resets to 0.
- **PATCH** increases for a release that only contains backward-compatible bug fixes.

Conventions:

- One `## [version] - YYYY-MM-DD` section per release.
- Group entries under `### Added`, `### Changed`, `### Deprecated`, `### Removed`, `### Fixed` or `### Security`.
- Entries are flat `-` bullets. Wrapped lines are indented two spaces. Prefix with the area when helpful (e.g. `Scanner: ...`).
- Version headings and the compare links at the bottom must match the `version` in `pyproject.toml`. The release workflow reads this file.

## [Unreleased]

### Changed

- Code cleanup and project maintenance.

### Fixed

- Unsupported games show a warning instead of failing.

## [1.1.2] - 2024-10-24

### Changed

- Slightly better handling of failed xEdit launches.

### Fixed

- Fixed a bug affecting TTW. Thanks to Hiraeth for reporting it.

## [1.1.1] - 2024-07-13

### Fixed

- Fixed some typos in the code from copy/pasting that prevented some games from working properly.

## [1.1.0] - 2024-06-26

### Added

- Game being managed by MO2 is now detected. The plugin will attempt to launch a matching executable, e.g. FO4Edit or SSEEdit.
- Supported games: Starfield, Fallout 76, Fallout 4, Fallout 4 VR, Skyrim SE, Skyrim, Skyrim VR, Enderal, Enderal SE, Fallout NV, Fallout 3, TTW, Oblivion, Nehrim
- Removed the explicit_game_arg setting as this is now always set automatically based on managed game.

## [1.0.0] - 2024-06-25

### Fixed

- Replaced Skyrim details with Fallout 4

### Changed

- Code cleanup
- Increased initial window size
- Only initially select active plugins
- Moved config variables to the top of the file in case people want to tweak them

[Unreleased]: https://github.com/wxMichael/MO2-BatchPluginCleaner/compare/v1.1.2...HEAD
[1.1.2]: https://github.com/wxMichael/MO2-BatchPluginCleaner/compare/v1.1.1...v1.1.2
[1.1.1]: https://github.com/wxMichael/MO2-BatchPluginCleaner/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/wxMichael/MO2-BatchPluginCleaner/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/wxMichael/MO2-BatchPluginCleaner/releases/tag/v1.0.0
