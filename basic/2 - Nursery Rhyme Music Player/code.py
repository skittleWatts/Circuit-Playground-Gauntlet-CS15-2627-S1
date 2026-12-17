"""Task Overview:
Whenever user presses either the A or B buttons:
    - A tune for a nursery rhyme of your choice plays note by note using play_tone()
    - You may look up the notes needed for this to work.
    - Additionally, you may choose to play a different, non-nursery rhyme song. It just so happens that nursery rhymes are typically short and simple.
"""
from adafruit_circuitplayground.express import cpx
import time

# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on

C = 262
D = 294
E = 330
F = 349
G = 392
A = 440

song = [
    C, C, G, G, A, A, G,
    F, F, E, E, D, D, C,
    G, G, F, F, E, E, D,
    G, G, F, F, E, E, D,
    C, C, G, G, A, A, G,
    F, F, E, E, D, D, C
]

while True:
    # Looping code goes here
    # - Checking for inputs
    # - Processing data
    # - Updating outputs
    # - And so on
    if cpx.button_a or cpx.button_b:
        for note_index, note in enumerate(song):
            if note_index == 6 or note_index == 13 or note_index == 20 or note_index == 27 or note_index == 34 or note_index == 41:
                cpx.play_tone(song[note], 0.6)
            else:
                cpx.play_tone(song[note], 0.3)

        time.sleep(0.1)
