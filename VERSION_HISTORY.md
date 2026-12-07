# Version History

Total estimated effort so far: ~9 hours

## v1.0.0 (release candidate)

Release status: prepared for validation; not published

* Includes the clipboard-first menu, Pause/Resume and Stop, top-three ranked history, and matching audio-level icons
* Adds persistent volume presets, installation guidance, and local player diagnostics
* Detects immediate player failure and preserves existing playback if URL resolution fails
* Fixes playback of public videos whose direct audio URLs return HTTP 403 by preferring HLS audio, with direct-audio fallback
* Fixes notifications containing Unicode or quotes by passing text as AppleScript arguments
* 34 unit tests and real ffplay controls with a local dummy-audio fixture pass
* A public history video was successfully decoded via HLS after direct WebM and M4A audio returned 403; fresh Alfred import and audible playback remain unverified for this rebuilt candidate. Other videos can still fail with bot verification or availability errors
* See `RELEASE_CHECKLIST.md` for the publication gate

No shipped-release effort has been added to the cumulative total for this candidate.

## v0.11.0

Release status: public feature release

Approximate implementation and release effort: ~1 hour

Highlights:

* Added up to three quick picks at the top of the Alfred results based on most-played history
* Replaced `Quick Pick:` and `Recent:` text prefixes with icon-only categorization for a cleaner list
* Added a modern custom icon set for URL playback, quick picks, recents, pause, resume, stop, and warning states
* Preserved the existing clipboard-first playback flow, five-item history model, and play-count tracking

Testing status:

* Unit-tested locally with `python3 -m unittest discover -s tests -p 'test_*.py'`
* Manually tested locally in Alfred after syncing the workflow directly and confirmed working

Release notes:

* This feature release ships later the same day as `v0.10.0`
* Release artifact: `YT Audio Player.alfredworkflow`
* SHA-256: `93f6263c2d741936febb8d8e941f71ada8b4d8f1a2e76942bbf9e796bf6485dc`

## v0.10.0

Release status: public feature release

Approximate implementation and release effort: ~1 hour

Highlights:

* Added simplified display titles for recent Alfred history items so repeated videos are easier to recognize
* Added per-video play counts directly in the Alfred recent-items subtitle
* Preserved the existing five-item recent-history model and URL-based deduplication behavior

Testing status:

* Unit-tested locally with `python3 -m unittest discover -s tests -p 'test_*.py'`
* Manually tested locally in Alfred after syncing the workflow directly and confirmed working

Release notes:

* This feature release ships fourteen days after `v0.9` and seven days after `v0.9.1`
* Release artifact: `YT Audio Player.alfredworkflow`
* SHA-256: `dfc4b79385b946f4b68c8760b8e254c04376afca2dfc4239422acad49cd5d489`

## v0.9.1

Release status: public patch release

Approximate implementation and release effort: ~1 hour

Highlights:

* Replaced the hardcoded Python 3.11 framework path in the Alfred workflow with `python3` from `PATH`
* Improved compatibility after macOS, Homebrew, Python, and Intel-versus-Apple-Silicon environment changes
* Preserved the existing playback, clipboard fallback, controls, and recent-history behavior

Testing status:

* Unit-tested locally with `python3 -m unittest discover -s tests -p 'test_*.py'`
* Manually tested locally in Alfred after the fix and confirmed working

Release notes:

* This patch release ships seven days after `v0.9`
* Release artifact: `YT Audio Player.alfredworkflow`
* SHA-256: `d5fa408f93cc20cdd566ff295e12f61105fc4841f289b28b3453d8cad64593f4`

## v0.9

Release status: public beta

Approximate implementation and release effort: ~6 hours

Highlights:

* Created an Alfred workflow that plays YouTube audio through `yt-dlp` and `ffplay`
* Added typed URL playback and clipboard fallback through the `yt` keyword
* Added pause, resume, and stop controls for the current audio session
* Added recent-history switching for the last five unique videos
* Improved Alfred result presentation with icons, human-friendly recent labels, and better result ordering

Testing status:

* Unit-tested locally for URL parsing, result rendering, history behavior, and Alfred action dispatch
* Manually tested locally for play, switch, pause, resume, stop, clipboard playback, and recent-item playback
* Not fully tested across different machines, Alfred versions, Python layouts, or dependency installations yet

Release notes:

* Feedback is welcome, especially around setup differences, compatibility issues, and Alfred behavior edge cases
* Release artifact: `YT Audio Player.alfredworkflow`
* SHA-256: `58c14b78a9f707d58db039c239221e806107d8a3defe87adbe9f3a2327c39641`
