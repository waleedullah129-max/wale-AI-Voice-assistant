"""
pyaudio.py  (compatibility shim)
----------------------------------
This file exists because the original PyAudio library doesn't yet have
a ready-made version for Python 3.14 on Windows.

PyAudioWPatch is a fork of PyAudio that DOES support Python 3.14, but it's
installed under the name "pyaudiowpatch" instead of "pyaudio".

This tiny file "pretends" to be pyaudio: when other code (like the
SpeechRecognition library) does `import pyaudio`, Python finds THIS file
first (because it's in the same folder), and it simply hands off
everything to the real pyaudiowpatch library underneath.

You don't need to understand this deeply — just keep this file in the
same folder as app.py, stt.py, etc. and everything will work normally.
"""

from pyaudiowpatch import *   # noqa
from pyaudiowpatch import PyAudio, paInt16, paContinue, paComplete  # noqa
