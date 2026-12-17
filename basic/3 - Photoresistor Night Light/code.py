"""Task Overview:
Whenever the light detected by the Circuit Playground Express drops below a certain threshold:
    - The NeoPixels light up.

Whenever the light detected rises above a certain threshold:
    - The NeoPixels turn off.
You may choose the threshold value so that the program works in an expected way.
"""

from adafruit_circuitplayground.express import cpx
import time

# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on

min_light = 25
WHITE = (255, 255, 255)
OFF = (0, 0, 0)

cpx.pixels.brightness = 0.3

while True:
    # Looping code goes here
    # - Checking for inputs
    # - Processing data
    # - Updating outputs
    # - And so on
    if cpx.light < min_light:
        cpx.pixels.fill(WHITE)
    else:
        cpx.pixels.fill(OFF)
    time.sleep(0.1)