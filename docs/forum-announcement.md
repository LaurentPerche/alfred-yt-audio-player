# Forum announcement draft — do not post until V1 validation is complete

Suggested title: YT Audio Player — YouTube audio in the background from Alfred

I built a small Alfred workflow to play YouTube audio without keeping a browser tab open. I use it for background music while working.

Copy a YouTube link and type `yt`, or type `yt` followed by a URL. The workflow uses yt-dlp and ffplay to play the audio in the background.

The menu puts the clipboard URL first, followed by Pause/Resume and Stop, three videos ranked by play count from your five most recent videos, and the audio-level setting. You can choose Max, Medium, or Low without changing the volume of other Mac apps.

Requirements: macOS, Alfred with Powerpack, Python 3.10+, yt-dlp, and ffplay (FFmpeg). The README includes dependency setup and troubleshooting.

[Source, screenshots, and setup](https://github.com/LaurentPerche/alfred-yt-audio-player)

[Releases](https://github.com/LaurentPerche/alfred-yt-audio-player/releases)

A few limitations: YouTube only; changing volume briefly reconnects the stream; restricted videos and YouTube bot checks may prevent playback. This does not bypass YouTube sign-in requirements.

Development disclosure: I built this with assistance from OpenAI Codex. The source is included for inspection. See the repository's release checklist for testing coverage and remaining limitations.

I'd welcome feedback on installation, playback reliability, or anything confusing in the menu. For bugs, please include your macOS, Alfred, Python, yt-dlp, and FFmpeg versions and the relevant error, with any private URLs removed.
