"""Task Overview:
Whenever user touches a capacitive touch pad:
    - The associated NeoPixel turns on or off, switching between its current state.
    - The associated NeoPixels are as follows:
        - A1 - 5, 6
        - A2 - 7, 8
        - A3 - 9
        - A4 - 0
        - A5 - 1, 2
        - A6 - 3
        - A7 - 4
"""

from adafruit_circuitplayground.express import cpx
import time

# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on

RED = (255, 0, 0)
OFF = (0, 0, 0)

cpx.pixels.brightness = 0.3

def off_and_on(pixels):
    for i in pixels:
        if cpx.pixels[i] == OFF:
            cpx.pixels[i] == RED
        else:
            cpx.pixels[i] == OFF

while True:
    # Looping code goes here
    # - Checking for inputs
    # - Processing data
    # - Updating outputs
    # - And so on
    if cpx.touch_A1:
        off_and_on([5, 6])
        while cpx.touch_A1:
            time.sleep(0.01)
    if cpx.touch_A2:
        off_and_on([7, 8])
        while cpx.touch_A2:
            time.sleep(0.01)
    if cpx.touch_A3:
        off_and_on([9])
        while cpx.touch_A3:
            time.sleep(0.01)
    if cpx.touch_A4:
        off_and_on([0])
        while cpx.touch_A4:
            time.sleep(0.01)
    if cpx.touch_A5:
        off_and_on([1, 2])
        while cpx.touch_A5:
            time.sleep(0.01)
    if cpx.touch_A6:
        off_and_on([3])
        while cpx.touch_A6:
            time.sleep(0.01)

    if cpx.touch_A7:
        off_and_on([4])
        while cpx.touch_A7:
            time.sleep(0.01)

