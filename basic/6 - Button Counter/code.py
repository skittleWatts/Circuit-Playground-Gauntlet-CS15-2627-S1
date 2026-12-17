"""Task Overview:
Whenever the user presses Button A:
    - Increase the count by 1
Whenever the user presses Button B:
    - Decrease the count by 1
While the count is positive, the count should be represented with:
    - A yellow neopixel lit up in the ones place value
    - A red neopixel lit up in the tens place value
    - A blue neopixel lit up in the hundreds place value
    - If there is overlap, the color should appear as expected when those colors are mixed (ie: red and yellow make orange, blue and red make purple, blue and yellow make green, all 3 should make white in this case)
Do not allow the count to be negative
"""

from adafruit_circuitplayground.express import cpx
import time

YELLOW = (255, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
ORANGE = (255, 100, 0)
PURPLE = (255, 0, 255)
GREEN = (0, 255, 0)
WHITE = (255, 255, 255)
OFF = (0, 0, 0)

cpx.pixels.brightness = 0.3
num_clicks = 0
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
    if cpx.button_a:
        num_clicks += 1
        while cpx.button_a:
            time.sleep(0.01)
    if cpx.button_b:
        if num_clicks > 0:
            num_clicks -= 1
            while cpx.button_b:
                time.sleep(0.01)
    num_ones = num_clicks % 10
    num_tens = (num_clicks // 10) % 10
    num_hundreds = (num_clicks // 10) % 10

    for i in range(10):
        if i < num_ones and i < num_tens and i < num_hundreds:
            cpx.pixels[i] = WHITE
        elif i < num_ones and i < num_tens:
            cpx.pixels[i] = ORANGE
        elif i < num_tens and i < num_hundreds:
            cpx.pixels[i] = PURPLE
        elif i < num_ones and i < num_hundreds:
            cpx.pixels[i] = GREEN
        elif i < num_ones:
            cpx.pixels[i] = YELLOW
        elif i < num_tens:
            cpx.pixels[i] = RED
        elif i < num_hundreds:
            cpx.pixels[i] = BLUE
        else:
            cpx.pixels[i] = OFF
    time.sleep(0.1)