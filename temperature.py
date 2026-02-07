from microbit import *


while True:
    # Standby: Show Duck
    display.show(Image.DUCK)
    
    # Press A to Start Game
    if button_a.was_pressed():
        display.clear()
        play_game()
        
    # Press B to see Temperature
    if button_b.was_pressed():
        temp = temperature()
        display.scroll(str(temp) + "C")
    
    sleep(100)