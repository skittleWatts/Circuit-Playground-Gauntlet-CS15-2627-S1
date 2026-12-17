"""Task Overview:
Whenever user shakes the Circuit Playground Express:
    - A random integer is chosen between 1-6.
    - The Circuit Playground Express lights up that many NeoPixels in a color of your choice.
"""
from adafruit_circuitplayground.express import cpx
import random
import time

RED = (255, 0, 0)
OFF = (0, 0, 0)

cpx.pixels.brightness = 0.3

# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on

while True:
    # Looping code goes here
    # - Checking for inputs
    # - Processing data
    # - Updating outputs
    # - And so on
    if cpx.shake():
        random_num = random.randint(1, 6)

        cpx.pixels.fill(OFF)

        for i in range(random_num):
            cpx.pixels[i] = RED

        time.sleep(0.1)