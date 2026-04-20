import board
import digitalio
import time

led = digitalio.DigitalInOut(board.LED)
led.direction = digitalio.Direction.OUTPUT

while True:
    led.value = True    # S
    time.sleep(0.2)
    led.value = False
    time.sleep(0.2)
    led.value = True
    time.sleep(0.2)
    led.value = False
    time.sleep(0.2)
    led.value = True
    time.sleep(0.2)
    led.value = False

    time.sleep(0.5)

    led.value = True    # O
    time.sleep(0.5)
    led.value = False
    time.sleep(0.5)
    led.value = True
    time.sleep(0.5)
    led.value = False
    time.sleep(0.5)
    led.value = True
    time.sleep(0.5)
    led.value = False

    time.sleep(0.5)

    led.value = True    # S
    time.sleep(0.2)
    led.value = False
    time.sleep(0.2)
    led.value = True
    time.sleep(0.2)
    led.value = False
    time.sleep(0.2)
    led.value = True
    time.sleep(0.2)
    led.value = False

    time.sleep(2.5)
