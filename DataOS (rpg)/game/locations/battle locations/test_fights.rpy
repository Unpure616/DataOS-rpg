image bossplacebug:
    animation
    "place holder/bossplacebug.png"
    yoffset 0
    ease .5 yoffset 10
    ease .5 yoffset 0
    repeat
image bug1:
    animation
    "art/bug1.png"
    yoffset 0
    ease .5 yoffset 10
    ease .5 yoffset 0
    repeat
image mbug3:
    animation
    "art/mbug3.png"
    yoffset 0
    ease .5 yoffset 10
    ease .5 yoffset 0
    repeat

transform defeat:
    yoffset 0 alpha 1 rotate 0
    ease .5 yoffset 50 alpha .8 rotate 30
    ease .5 yoffset 100 alpha .7 rotate -25
    ease .5 yoffset 150 alpha .6 rotate 20
    ease .5 yoffset 200 alpha .4 rotate -15
    ease .5 yoffset 250 alpha .3 rotate 7
    ease .5 yoffset 300 alpha .2 rotate 0
  
label fight:
    scene ice
    stop music
    play music bug_bing loop
    show bossplacebug at truecenter
    show bug1 at left
    show mbug3 at  right 
    python:
        charmax_HP = 1000
        char_HP = 1000
        
        tigermax_HP = 2000
        tiger_HP = 2000
        
        while True:
            while tiger_HP >= 1:
                tiger_HP = tiger_HP - 10
                stats_frame("bug king", 4, tiger_HP, tigermax_HP, xalign=0.75, yalign=0.0)
                stats_frame("Avery", 1, 86, 86, xalign=0.0, yalign=0.0)
                renpy.pause(0.05)
            break
            
    play audio placebug 
    show bug1 at defeat 
    show mbug3 at defeat
    show bossplacebug at defeat
    
    "bugking" "wow what an asshole!"
    hide bug1 
    hide mbug3
    hide bossplacebug 
    stop music
    jump ask_question