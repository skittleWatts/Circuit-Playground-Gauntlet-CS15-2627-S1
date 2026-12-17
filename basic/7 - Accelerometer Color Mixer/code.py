"""Task Overview:
The Circuit Playground is continuously checking the values from the accelerometer. Map the accelerometer values to RGB values for the NeoPixels:
    - The accelerometer has a minimum of -9.81 and a maximum of 9.81
    - Map the values so that:
        -9.81 -> 0
        9.81  -> 255
    - The different axis of the accelerometer should control different colors on the Circuit Playground NeoPixels:
        - X -> Red
        - Y -> Green
        - Z -> Blue
"""

from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.3

def get_colour(val): #AI definitely helped with this math I don't get it
    val = max(-9.81, min(9.81, val))
    return int((val + 9.81) / 19.62 * 255)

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
    x, y, z = cpx.acceleration

    red = get_colour(x)
    green = get_colour(y)
    blue = get_colour(z)

    cpx.pixels.fill((red, green, blue))
    time.sleep(0.01)