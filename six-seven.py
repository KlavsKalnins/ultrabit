from microbit import *

while True:
    if button_a.is_pressed():
        display.show("6")
    elif button_b.is_pressed():
        display.show("7")
    else:
        # This clears the screen or shows a default when no button is held
        display.show(Image.DUCK)
    
    # A tiny sleep (10ms) helps the processor stay cool
    sleep(10)