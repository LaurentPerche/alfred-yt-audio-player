#!/usr/bin/env python3
"""Check packaged player controls with local audio and isolated temporary state.

YouTube resolution is stubbed; this does not prove live or audible playback.
"""

import importlib.util
import os
from pathlib import Path
import tempfile
import zipfile
import wave

root = Path(__file__).resolve().parent.parent
with tempfile.TemporaryDirectory(prefix='yt-v1-smoke-') as temp:
    temp = Path(temp)
    bundle = temp / 'workflow'
    with zipfile.ZipFile(root / 'dist/YT Audio Player.alfredworkflow') as package:
        assert package.testzip() is None
        assert not any('__pycache__' in name or name.endswith('.pyc') for name in package.namelist())
        package.extractall(bundle)
    data = temp / 'data'
    os.environ['alfred_workflow_data'] = str(data)
    os.environ['SDL_AUDIODRIVER'] = 'dummy'
    spec = importlib.util.spec_from_file_location('yt_release', bundle / 'yt_audio_workflow.py')
    player = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(player)
    player.notify = lambda *args: None
    audio = temp / 'silence.wav'
    with wave.open(str(audio), 'wb') as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(8000)
        wav.writeframes(bytes(8000 * 2 * 60))
    player.resolve_audio = lambda url: ('Local smoke fixture', str(audio))
    print('PASS: clean package extraction and import', flush=True)
    try:
        player.start_playback('https://www.youtube.com/watch?v=jNQXAC9IVRw', announce=False)
        assert player.current_state()
        print('PASS: real ffplay startup with local WAV fixture (dummy audio output; YouTube resolution stubbed)', flush=True)
        player.pause_playback()
        assert player.current_state()['paused']
        player.resume_playback()
        assert not player.current_state()['paused']
        print('PASS: pause and resume', flush=True)
        player.command_set_volume(['low'])
        assert player.current_state()['volume_percent'] == 25
        print('PASS: volume reconnect and persistence', flush=True)
        player.start_playback('https://youtu.be/jNQXAC9IVRw', announce=False)
        assert player.current_state()
        print('PASS: switch playback using short URL', flush=True)
        def unavailable(url):
            raise RuntimeError('Unavailable video fixture')
        player.resolve_audio = unavailable
        try:
            player.start_playback('https://www.youtube.com/watch?v=00000000000', announce=False)
        except RuntimeError:
            assert player.current_state()
            print('PASS: simulated unavailable video reports failure and preserves existing playback', flush=True)
        else:
            raise AssertionError('Expected unavailable video failure')
    finally:
        player.stop_existing_playback()
        assert not player.current_state()
        print('PASS: stop and cleanup', flush=True)
