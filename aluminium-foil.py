from microbit import *
import music

while True:
    # When the 3V electricity flows into Pin 0...
    if pin0.read_digital() == 1:
        display.show(Image.ANGRY)
        music.play(music.BA_DING, loop=True, wait=False)
        sleep(1000)
    else:
        display.show(Image.ASLEEP)
        music.stop()
    sleep(100)