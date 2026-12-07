# Alfred YT Audio Player

Play YouTube links as background audio directly from Alfred on macOS using `yt-dlp` and `ffplay`, without keeping YouTube open in Chrome or any other browser.

Current public release: `v0.11.0`

V1 release candidate: `v1.0.0` (validation in progress)

This is an early public release. It works well in local testing, but it has not been fully tested across different macOS and Alfred setups yet. Feedback, bug reports, and edge cases are very welcome.

## What It Does

* Type `yt <youtube-url>` to play a YouTube video as audio from Alfred.
* Type `yt` with no URL to play the YouTube link currently in the clipboard.
* Play audio in the background without leaving YouTube open in a web browser.
* Stop the current audio automatically when a new item is played.
* Pause, resume, or stop playback from Alfred while audio is active.
* Choose a persistent Max, Medium, or Low audio level without changing the volume of other Mac apps.
* Choose from the three most-played videos in your five-item recent history, with shorter labels and per-video play counts.
* Surface up to three most-played videos from recent history below the clipboard URL and playback controls when you open `yt`.
* See Alfred notifications when playback starts, pauses, resumes, stops, or fails.

## Why It Exists

This workflow is for people who already live in Alfred and want a fast way to:

* turn a YouTube URL into background audio
* listen to long videos, talks, interviews, or music without keeping a browser tab open
* switch between a fresh link, the clipboard, and recent history with minimal friction

## Screenshots

Current design: clipboard playback first, then playback controls, the three most-played videos, and audio level last:

![Alfred results showing clipboard playback, Pause, Stop, three videos ranked by play count, and the matching audio-level icon](docs/screenshots/alfred-search-results.png)

Active playback controls inside Alfred:

![Alfred showing pause and stop controls for the current audio session](docs/screenshots/alfred-playback-controls.png)

Audio-level choices with matching speaker icons (`yt volume`):

![Alfred audio-level chooser showing Medium, Low, and Max with matching blue speaker icons](docs/screenshots/alfred-audio-levels.png)

## Release Notes

The V1 release candidate includes workflow-specific audio levels:

* type `yt volume` and choose Max (100%), Medium (55%), or Low (25%)
* apply a changed level to current playback with a brief reconnect, then keep it as the default
* leave macOS system volume and audio from other apps unchanged
* use Max by default for backward-compatible playback
* keep the clipboard URL first, followed by Pause/Resume, Stop, up to three most-played videos, and audio level last
* preserve this menu order instead of allowing Alfred's learned selections to reorder it

When audio is already playing, selecting a new level restarts the background stream at approximately the same position so the change is immediately audible. This can cause a brief reconnect because `ffplay` does not expose reliable live volume control for this background process.

`v0.11.0` improves first-glance playback selection inside Alfred.

Highlights:

* surface up to three most-played videos first as quick picks
* replace `Quick Pick:` and `Recent:` title prefixes with icon-only categorization
* refresh playback and action icons with a more modern custom visual style
* keep the same Alfred-first playback, clipboard, history, and background-audio workflow

Known caveat:

* this release is still not fully tested on every macOS, Alfred, Python, or `ffplay` setup yet

## Requirements

* Alfred with Powerpack
* macOS
* `yt-dlp`
* `ffplay`
* Python 3.10 or newer (`python3`)
* Deno (JavaScript runtime for current yt-dlp YouTube extraction)

The workflow runs `python3` from `PATH` and searches standard Apple Silicon and Intel Homebrew locations. Python 3.10+ is required; the macOS-provided Python may be too old.

## Supported URL Formats

The workflow currently accepts common YouTube link formats including:

* `https://www.youtube.com/watch?v=...`
* `https://youtu.be/...`
* `https://www.youtube.com/shorts/...`
* `https://www.youtube.com/live/...`

## Repo Layout

* `workflow/`
  Contains the Alfred workflow source, including `info.plist` and the Python script Alfred runs.
* `tests/`
  Contains unit tests for URL parsing, history handling, and Script Filter behavior.
* `scripts/package_workflow.sh`
  Packages the `workflow/` directory into an `.alfredworkflow` file in `dist/`.

## Install

1. Install [Homebrew](https://brew.sh/) if needed, then install the dependencies in Terminal:

```zsh
brew install python yt-dlp ffmpeg deno
python3 --version
ffplay -version
```

Python must be 3.10 or newer. `ffplay` is provided by FFmpeg; check that your installation includes it.

2. Download **YT Audio Player.alfredworkflow** from [GitHub Releases](https://github.com/LaurentPerche/alfred-yt-audio-player/releases/latest), open it, and import it into Alfred with Powerpack.
3. Copy a public YouTube video URL, open Alfred, and type `yt`.

Deno provides the JavaScript runtime used by current yt-dlp releases for YouTube extraction; see the [yt-dlp runtime setup guide](https://github.com/yt-dlp/yt-dlp/wiki/EJS).

The workflow does not install dependencies automatically. You do not need a YouTube account, API key, or browser cookies for ordinary public videos.

### Build from source

```zsh
./scripts/package_workflow.sh
open "dist/YT Audio Player.alfredworkflow"
```

### Troubleshooting

* **Missing dependency:** run the commands above and confirm `command -v python3 yt-dlp ffplay` points to your installed tools. Alfred searches `/opt/homebrew/bin` and `/usr/local/bin` first.
* **Python error:** check `python3 --version` in Terminal; versions older than 3.10 cannot run this workflow.
* **YouTube extraction error:** run `brew upgrade yt-dlp`, check your connection, and try a public video without sign-in or regional restrictions.
* **403 Forbidden:** this candidate prefers public HLS audio because direct media URLs may be rejected. Reimport the updated package if you installed an earlier V1 candidate. This does not bypass unavailable-video or sign-in restrictions.
* **Player exits or no sound:** check your Mac output device and selected workflow audio level. Open Alfred's workflow debugger for action errors; `ffplay.log` in the workflow data directory contains player diagnostics from the latest launch. Surviving the brief startup check confirms the process is running, not that audible output is guaranteed.
* **Reporting a bug:** include macOS, Alfred, Python, yt-dlp, and FFmpeg versions plus the relevant error. Review logs before sharing: they may contain video titles, URLs, or temporary stream links.

## Usage

* `yt https://www.youtube.com/watch?v=...`
* `yt https://youtu.be/...`
* `yt`
* `yt volume`

When you type only `yt`, Alfred shows:

* `Play clipboard URL` first if the clipboard contains a valid YouTube URL
* Pause (or Resume when paused), then Stop, when audio is active
* up to three most-played videos from the five-item recent history, highest play count first; ties favor the most recently played (videos with only one play are included)
* no additional recent-video rows in the default menu
* the current audio level last, with Max, Medium, and Low available through `yt volume`
* simplified recent-item names when the original YouTube title is noisy
* how many times each recent video has been played

## State Storage

The workflow stores runtime state in Alfred's workflow data directory:

* `state.json`
  Tracks the active playback PID, URL, title, and start time
* `history.json`
  Tracks the five most recent unique plays, simplified recent-item labels, and per-video play counts
* `settings.json`
  Stores the selected Max, Medium, or Low audio level
* `ffplay.log`
  Stores diagnostics for the latest player launch locally

The workflow bundle also includes matching custom icon assets for quick picks, recent items, playback controls, audio levels, and warning states inside Alfred.

## Known Limits

* v1 only supports YouTube URLs
* pause and resume are process-level controls built on `ffplay`, so very occasional stream reconnection quirks may still need a fresh play action
* changing the audio level during playback briefly reconnects the stream near the current position because `ffplay` does not expose reliable live volume control for this background process
* error handling is surfaced through Alfred result rows and script failures rather than a custom UI

## Ideal GitHub Topics

If you publish this repo on GitHub, these topics are a good fit:

* `alfred-workflow`
* `alfred`
* `youtube`
* `youtube-audio`
* `yt-dlp`
* `ffplay`
* `macos`
* `productivity`

## Feedback

If you try this workflow and hit a bug, confusing interaction, or compatibility issue, feedback is welcome. The most useful reports include:

* your macOS version
* your Alfred version
* whether `yt-dlp` and `ffplay` are installed through Homebrew or another method
* the Alfred debug log lines around the failing action

## Keywords

Search terms for discoverability:

* Alfred workflow
* Alfred YouTube player
* Alfred YouTube audio
* Alfred audio player
* Alfred background audio
* Alfred clipboard workflow
* yt-dlp Alfred
* ffplay Alfred
* macOS YouTube audio player
* YouTube audio workflow
* Play YouTube audio from Alfred
* Listen to YouTube in Alfred
* Play YouTube without browser
* Background YouTube audio on macOS
* Alfred media control
* Alfred recent history workflow

## Development disclosure

This workflow was developed with assistance from OpenAI Codex. Its Python source is included in the workflow and available in this repository for inspection. Automated tests and testing limitations are documented in [RELEASE_CHECKLIST.md](RELEASE_CHECKLIST.md).
