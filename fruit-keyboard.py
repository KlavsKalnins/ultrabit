from microbit import *


while True:
    if pin0.is_touched():
        display.show("0")
        # 'a4:1' means Note A, Octave 4, for 1 tick
    
    elif pin1.is_touched():
        display.show("1")
        
    elif pin2.is_touched():
        display.show("2")
        
    else:
        # Show a dot so we know it's on
        display.show(".")
        
    sleep(20)