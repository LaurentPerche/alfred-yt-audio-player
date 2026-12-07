# V1 Release Checklist

Status: `v1.0.0` is a release candidate, not a published stable release.

## Completed locally — 2026-12-07

- [x] Default menu: valid clipboard URL, Pause/Resume, Stop, up to three most-played videos, audio level last
- [x] Matching custom volume icon and current Alfred screenshots
- [x] Python 3.10+ requirement, dependency installation, and troubleshooting documented
- [x] Packaging script executable; workflow metadata set to 1.0.0
- [x] Resolver timeout, audio format selection, and immediate player failure handling
- [x] HLS audio preference with direct-audio fallback; public history video decoded successfully after direct audio returned 403
- [x] Unicode and quoted notification text passed safely as AppleScript arguments
- [x] Failed resolution preserves the current player
- [x] Player diagnostics saved locally in `ffplay.log`
- [x] AI assistance disclosed in README and forum draft
- [x] 34 unit tests pass
- [x] Workflow plist and ZIP checked; clean extraction and Python import pass
- [x] Real ffplay startup, pause/resume, volume reconnect, switching, and stop pass with an isolated local WAV fixture and dummy audio output
- [x] Simulated unavailable-video failure preserves real fixture playback

Reproduce the local fixture check with `./scripts/package_workflow.sh` followed by `python3 scripts/smoke_workflow.py`.

The fixture smoke check does not validate YouTube extraction, audible sound, or a fresh Alfred import.

## Required before publishing stable V1

- [ ] Choose a license (MIT or intentionally leave unlicensed)
- [ ] Import the exact candidate `.alfredworkflow` into Alfred
- [ ] Play a public YouTube URL from the clipboard and confirm audible output
- [ ] Switch to another video, then Pause, Resume, and Stop
- [ ] Change Max/Medium/Low during playback; confirm sound changes and the preset survives reopening Alfred
- [ ] Try an unavailable video and confirm an understandable failure with existing playback preserved
- [ ] Review the final diff, merge to `master`, and publish the verified artifact as `v1.0.0`
- [ ] Update README, roadmap, and version history from candidate to published status

Live YouTube validation was attempted on 2026-12-07. YouTube returned HTTP 429 and a bot-verification error for a public test video. No cookies or authentication workaround was introduced. A later check reproduced direct-media HTTP 403 on a history video and successfully decoded one second of that same video using HLS audio. Full audible Alfred playback remains unverified for the rebuilt candidate.

## Recommended external testing

- [ ] A second user validates a fresh install and dependency setup
- [ ] Validate both Apple Silicon and Intel before claiming both are tested
- [ ] Validate the minimum supported Python version separately (local tests used Python 3.15.2)

## Promotion

- [ ] Review `docs/forum-announcement.md` and replace the candidate download link with the stable release link after publication
- [ ] Post to Alfred's Share your Workflows forum when stable V1 is published

The forum announcement is a draft; it has not been posted.
