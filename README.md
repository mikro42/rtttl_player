# rtttl_player
python audio player and parser for .txt file content of (nokia) RingTone Text Transfer Language 
Find english below.

# RTTTL (RingTone Text Transfer Language) Player für Python

RTTTL ist ein Textformat, mit dem in den 90er‑Jahren Klingeltöne per SMS verschickt wurden. Braucht man das heute noch? Auf jeden Fall. Für Bastelprojekte mit Arduino oder ESP32 eignet es sich hervorragend, um Melodien einfach abzuspielen. Auch im Schulunterricht, wenn Soundausgabe auf dem Arduino behandelt wird, kann der Player helfen: Aus tausenden RTTTL‑Textdateien lässt sich per einfachem „print“ ein Array aus Frequenzen als C‑Code erzeugen. Ziel ist weniger, den Player selbst auf den Mikrocontroller zu bringen, sondern aus einem großen Fundus an Soundfiles die passende Melodie für Geräte mit knappen Ressourcen bereitzustellen.

Der Code kombiniert Ideen aus
https://flothesof.github.io/gameboy-sounds-in-python.html
und
https://github.com/lneuhaus/pysine,
wobei hier auf pysine verzichtet wird und die Funktion sine direkt implementiert ist.

Eine große Sammlung von Klingeltönen findet sich unter:
http://arcadetones.emuunlim.com/ringtones_r/
bzw.
https://picaxe.com/rtttl-ringtones-for-tune-command/

## Installation und Ausführung
```
python3 -m venv .venv
source .venv/bin/activate
pip install sounddevice
python3 rtttl_play.py
```
-----------------------------------------------------------
# RTTTL (RingTone Text Transfer Language) Player for Python

RTTTL is a text format used in the 1990s to send ringtones via SMS. Do we still need it today? Absolutely. It’s perfect for hobby projects with Arduino or ESP32 when you want to play simple melodies. It’s also useful in educational settings: when teaching sound output on Arduino, this player can quickly convert any of thousands of RTTTL text files into a C‑array of frequencies using a simple “print” statement. The goal is not to run the player on the microcontroller itself, but to select and convert melodies from a large library for devices with very limited resources.

The code combines ideas from
https://flothesof.github.io/gameboy-sounds-in-python.html
and
https://github.com/lneuhaus/pysine,
but avoids using pysine by providing the sine function directly.

A large collection of ringtones is available at:
http://arcadetones.emuunlim.com/ringtones_r/
and
https://picaxe.com/rtttl-ringtones-for-tune-command/

## Installation and Execution
```
python3 -m venv .venv
source .venv/bin/activate
pip install sounddevice
python3 rtttl_play.py
```
