# Batch Plugin Cleaner

Download the plugin from Nexus Mods: <https://www.nexusmods.com/fallout4/mods/85067>

A plugin for [Mod Organizer 2](https://github.com/ModOrganizer2/modorganizer) that cleans a whole load order with one button.  
It runs xEdit's Quick Auto Clean on every plugin you pick, one after another, so you don't have to do it by hand.

It started as a Skyrim plugin by bluebuiy and was reworked for Fallout 4 and other games.  
It detects MO2's managed game and launches the matching xEdit (FO4Edit, SSEEdit, etc).

**Supported games:** Starfield, Fallout 76, Fallout 4, Fallout 4 VR, Skyrim SE, Skyrim, Skyrim VR, Enderal, Enderal SE, Fallout NV, Fallout 3, TTW, Oblivion, Nehrim

## Installing

Drop `BatchPluginCleaner.py` into MO2's `plugins` folder and restart MO2. Needs MO2 2.5.2 or newer.

## Development

The project uses [uv](https://docs.astral.sh/uv/) to manage Python (3.12) and dependencies.

```sh
uv sync                  # create the venv and install dependencies
uv run ruff check        # lint
uv run ruff format       # format (tabs, 140 columns)
uv run ty check          # type check
```

### Git hook

A `pre-push` hook checks `CHANGELOG.md` before a release tag is pushed. It runs when you push a `v*` tag, and stops the push if the changelog isn't ready for that version.  
Hooks need to be enabled per clone:

```sh
git config core.hooksPath .githooks
```

### Releasing

1. Update `version` in `pyproject.toml`
2. Move Unreleased [CHANGELOG.md](CHANGELOG.md) entries to a new `## [X.Y.Z]` heading and update the compare links at the bottom.
2. Commit, then tag and push: `git tag vX.Y.Z` and `git push origin vX.Y.Z`.

The release workflow builds the zip, creates the GitHub release from the changelog, and uploads to Nexus Mods.  
Fork repos need these secrets and variables configured per [Nexus-Mods/upload-action](https://github.com/Nexus-Mods/upload-action):  
`NEXUSMODS_API_KEY`, `NEXUSMODS_MOD_ID`, `NEXUSMODS_FILE_ID`
