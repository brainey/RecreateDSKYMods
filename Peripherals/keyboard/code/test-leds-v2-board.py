import time
import board
import digitalio
import neopixel

# 1. Enable power to the onboard NeoPixel (GPIO 11)
neo_power = digitalio.DigitalInOut(board.NEOPIXEL_POWER)
neo_power.direction = digitalio.Direction.OUTPUT
neo_power.value = True

# 2. Initialize the onboard NeoPixel (GPIO 12)
onboard_pixel = neopixel.NeoPixel(board.NEOPIXEL, 1, brightness=0.5, auto_write=False)

# 3. Initialize external strips on D0 and D1 (adjust num_pixels to match your strips)
strip0 = neopixel.NeoPixel(board.D1, 28, brightness=0.3, auto_write=False)
strip1 = neopixel.NeoPixel(board.D0, 10, brightness=0.3, auto_write=False)

while True:
    # Set Red
    onboard_pixel.fill((255, 0, 0))
    strip0.fill((255, 0, 0))
    strip1.fill((255, 0, 0))
    onboard_pixel.show()
    strip0.show()
    strip1.show()
    time.sleep(1)

    # Set Green
    onboard_pixel.fill((0, 255, 0))
    strip0.fill((0, 255, 0))
    strip1.fill((0, 255, 0))
    onboard_pixel.show()
    strip0.show()
    strip1.show()
    time.sleep(1)

    # Set Blue
    onboard_pixel.fill((0, 0, 255))
    strip0.fill((0, 0, 255))
    strip1.fill((0, 0, 255))
    onboard_pixel.show()
    strip0.show()
    strip1.show()
    time.sleep(1)

    # Set White
    onboard_pixel.fill((255, 255, 255))
    strip0.fill((255, 255, 255))
    strip1.fill((255, 255, 255))
    onboard_pixel.show()
    strip0.show()
    strip1.show()
    time.sleep(1)
