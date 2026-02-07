from microbit import *

while True:
    if microphone.was_event(SoundEvent.LOUD):
        display.show(Image.HAPPY)
        sleep(2000)
    else:
        display.clear()