#Kombination von: https://flothesof.github.io/gameboy-sounds-in-python.html
#und: https://github.com/lneuhaus/pysine
#um Melodien zu spielen
#Klingeltoene verlinkt unter: http://arcadetones.emuunlim.com/ringtones_r/
# bzw: https://picaxe.com/rtttl-ringtones-for-tune-command/

#wunschliste (nicht umgesetzt):
#Aufruf mit Dateinamen ringtone.txt als Parameter. Einlesen der einen/ersten Zeile. Abspielen.
#Dann Dateinamen dieser Datei dafuer ausfuehrbar machen: chmod a+x ...py
#Dateien aus zipfile von picaxe oben entpacken
#Alle nacheinander abspielen (um brauchbare Stuecke zu finden) mit:
# find -type f -name '*.txt' -size 1k -exec sh -c "my_sound3 {}" \;

#Als Ergaenzung: Wenn der 1. Aufrufparameter zwei Doppelpunkte enthaelt, 
#dann ist es kein Dateiname, sondern Das Musikstueck selbst. Das soll dann direkt gespielt werden.

import re
import numpy
import sounddevice as sd

duration = re.compile("^[0-9]+")
pitch = re.compile("[\D]+[\d]*")

#spielt die Frequenz als Sinuswelle. Stammt aus dem nur noch schwer installierbaren: pip install pysine
def sine(freq, t_max, volume=0.8, samplerate=44100):
    t = numpy.linspace(0, t_max, int(samplerate * t_max), endpoint=False)
    wave = volume * numpy.sin(2 * numpy.pi * freq * t)
    sd.play(wave, samplerate)
    sd.wait()

def play_melody(melody):
    duration = re.compile("^[0-9]+")
    pitch = re.compile("[\D]+[\d]*") 

    if melody[-1:] == ",":    # some files ends with "," instead of an note
        melody = melody[:-1]  # if so cut last character

    print("---------------------------------------------")
    print(re.split('[:]+', melody, flags=re.IGNORECASE))
    # splits the song (by ":") into a list with songtitle, default values, melody by notes
    melody_list = re.split('[:]+', melody, flags=re.IGNORECASE)
#    print('Songtitle = ', melody_list[0])

    # splits the default values (by ","). Then casts an assign them.
    melody_defaults = re.split('[,]+', melody_list[1], flags=re.IGNORECASE) 
    melody_duration = int(melody_defaults[0][-1]) # last character
#    print(melody_duration)
    melody_octave = int(melody_defaults[1][-1]) # last character
#    print(melody_octave)
    bpm = int(melody_defaults[2][2:])
#    print(bpm)
    measure_duration = 4 * 60. / bpm #usually it's 4/4 measures

#    print("Melody: ", melody_list[2])
    melody = melody_list[2]
    for note in melody.split(','):
        # regexp matching
        duration_match = duration.findall(note)
        pitch_match = pitch.findall(note)
        
        # duration 
        if len(duration_match) == 0:
#            t_max = 1/4. #replace by default from song
            t_max = 1/float(melody_duration)
        else:
            t_max = 1/float(duration_match[0])
        if "." in pitch_match[0]:
            t_max *= 1.5
            pitch_match[0] = "".join(pitch_match[0].split("."))
        t_max = t_max * measure_duration
        
        # pitch
        if pitch_match[0] == 'p':
            freq = 0
        else:
            if pitch_match[0][-1] in ["4", "5", "6", "7"]: # octave is known
                octave = ["4", "5", "6", "7"].index(pitch_match[0][-1]) + 4 
                height = pitch_match[0][:-1]
            else: # octave is not known
#                octave = 5 #replace by default from song
                octave = float(melody_octave)
                height = pitch_match[0]
            freq = 261.626 * 2 ** ((["c", "c#", "d", "d#", "e", "f", "f#", "g", "g#", "a", "a#", "b"].index(height) / 12. + octave - 4))  
            
        # generiert den sound
        # spiele mit dem "print" unten um Melodien als Liste von Toenen zu erstellen.
        # so laesst sich bspw. Quellcode zur Soundausgabe fuer Arduino&Co erzeugen.
#        print(t_max, freq)
        sine(freq, t_max)  # plays sine wave at "freq" Hz for t_max duration in seconds

#Hier einige Melodien. Die letzte nicht auskommentierte Zeile gewinnt beim Abspielen.

#melody = "Axel-F:d=4,o=5,b=125:g,8a#.,16g,16p,16g,8c6,8g,8f,g,8d.6,16g,16p,16g,8d#6,8d6,8a#,8g,8d6,8g6,16g,16f,16p,16f,8d,8a#,2g,p,16f6,8d6,8c6,8a#,g,8a#.,16g,16p,16g,8c6,8g,8f,g,8d.6,16g,16p,16g,8d#6,8d6,8a#,8g,8d6,8g6,16g,16f,16p,16f,8d,8a#,2g"

melody = "Bach - Toccata : d=4,o=5,b=125:a,16d6,16a,16e6,16a,16f6,16a,16d6,16a,16e6,16a,16f6,16a,16g6,16a,16e6,16a,16f6,16a,16g6,16a,16a6,16a,16f6,16a,16g6,16a,16a6,16a,16a#6,16a,16g6,16a,16a6,16a,16f6,16a,16g6,16a,16e6,16a,16f6,16a,16d6,16a,16e6,16a,16c#6,16a,2d6,"

#melody = "Abba - Money Money Money :d=4,o=4,b=112:8e7,8e7,8e7,8e7,8e7,8e7,16e6,16a6,16c7,16e7,8d#7,8d#7,8d#7,8d#7,8d#7,8d#7,16f6,16a6,16c7,16d#7,d7,8c7,8a6,8c7,c7,2a6,32a6,32c7,32e7,8a7,"

#melody = "TakeOnMe:d=4,o=4,b=160:8f#5,8f#5,8f#5,8d5,8p,8b,8p,8e5,8p,8e5,8p,8e5,8g#5,8g#5,8a5,8b5,8a5,8a5,8a5,8e5,8p,8d5,8p,8f#5,8p,8f#5,8p,8f#5,8e5,8e5,8f#5,8e5,8f#5,8f#5,8f#5,8d5,8p,8b,8p,8e5,8p,8e5,8p,8e5,8g#5,8g#5,8a5,8b5,8a5,8a5,8a5,8e5,8p,8d5,8p,8f#5,8p,8f#5,8p,8f#5,8e5,8e5"

play_melody(melody)

