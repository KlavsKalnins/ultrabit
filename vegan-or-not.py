from microbit import *

# Simple list: (Image, Correct Button 'a' or 'b')
animals = [
    (Image.DUCK, 'a'),   # Round 1 (Always Duck)
    (Image.SNAKE, 'b'),  # Round 2
    (Image.COW, 'a'),    # Round 3
    (Image.GHOST, 'b'),  # Round 4
    (Image.RABBIT, 'a')  # Round 5
]

while True:
    # STANDBY MODE: Show Duck until A is pressed
    display.show(Image.DUCK)
    
    if button_a.was_pressed():
        # START GAME
        score = 0
        display.clear()
        sleep(500)
        
        # Loop through our 5 animals
        for round in range(5):
            img = animals[round][0]
            ans = animals[round][1]
            
            display.show(img)
            
            # Wait for input
            choice = ""
            while True:
                if button_a.was_pressed():
                    choice = "a"
                    break
                if button_b.was_pressed():
                    choice = "b"
                    break
                sleep(10)
            
            # Check result
            if choice == ans:
                display.show(Image.YES)
                score += 1
            else:
                display.show(Image.NO)
            
            sleep(800)
            display.clear()
            sleep(200)
            
        # FINAL SCORE
        # Just show the number, no text
        display.show(str(score))
        sleep(3000)
        display.clear()