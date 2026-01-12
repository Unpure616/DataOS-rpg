
# Declare characters used by this game. The color argument colorizes the
# name of the character.
init -100:
    default gender = None
    $ import random

# these are the charecters speaking. the first letter of their name will be used to indicate the charecter. 
# and the gender will be shown by the first letter. so say male Windows would be: wb.
# if a names begining letter overlaps with an existing name. than add the letter next to it. 
# males:


#NDC aka none dateable charecters
define data = Character("DataOS")

# charecter gender by players choice 1 = female whilest 0 equals male while 2 = mix



# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.
   
    stop music 

    scene ice

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

  

    # These display lines of dialogue.

    play sound openos

    data "haiii and welcome to DataOS" with dissolve 
    play music maintheme2 loop
    data "im the biggest collection of Datable OS'es"
    data "before we begin"
    data "you must configure what you want your OS'es dateables to look like"
   
    menu pick_gender:
        data "male or female or mixed?" with dissolve

        "all female":
            data "good choice"
            $ gender = 1
            $ win_gen = 1
            $ lin_gen = 1
            $ red_gen = 1
            $ mac_gen = 1
            $ and_gen = 1
            $ hai_gen = 1
            $ dos_gen = 1
            $ bsd_gen = 1
            $ beo_gen = 1
            $ tem_gen = 1
            $ uni_gen = 1
            $ ami_gen = 1
            $ gcolor = "#e2a8ff"
        "all male":
            data "great choice"
            $ gender = 0
            $ win_gen = 0
            $ lin_gen = 0
            $ red_gen = 0
            $ mac_gen = 0
            $ and_gen = 0
            $ hai_gen = 0
            $ dos_gen = 0
            $ bsd_gen = 0
            $ beo_gen = 0
            $ tem_gen = 0
            $ uni_gen = 0
            $ ami_gen = 0
            $ gcolor = "#57bcff"
        "mix":
            data "nice choice"
            $ from a import reset
            $ reset()
            $ win_gen = random.randint(0,1)
            $ lin_gen = random.randint(0,1)
            $ red_gen = random.randint(0,1)
            $ mac_gen = random.randint(0,1)
            $ and_gen = random.randint(0,1)
            $ hai_gen = random.randint(0,1)
            $ dos_gen = random.randint(0,1)
            $ bsd_gen = random.randint(0,1)
            $ beo_gen = random.randint(0,1)
            $ tem_gen = random.randint(0,1)
            $ uni_gen = random.randint(0,1)
            $ ami_gen = random.randint(0,1)
        
    $ winpro = osp[5 * win_gen:5 * win_gen + 5]
    $ linpro = osp[5 * lin_gen:5 * lin_gen + 5]
    $ macpro = osp[5 * mac_gen:5 * mac_gen + 5]
    $ andpro = osp[5 * and_gen:5 * and_gen + 5]
    $ unipro = osp[5 * uni_gen:5 * uni_gen + 5]
    $ redpro = osp[5 * red_gen:5 * red_gen + 5]
    $ tempro = osp[5 * tem_gen:5 * tem_gen + 5]
    $ amipro = osp[5 * ami_gen:5 * ami_gen + 5]
    $ bsdpro = osp[5 * bsd_gen:5 * bsd_gen + 5]
    $ beopro = osp[5 * beo_gen:5 * beo_gen + 5]
    $ haipro = osp[5 * hai_gen:5 * hai_gen + 5]
    $ dospro = osp[5 * dos_gen:5 * dos_gen + 5]
        

    # show windowsi at truecenter
    # if win_gen:
    #     w "wow i look pretty"
    # else:
    #     w "wow Handsome"
     
    # show linuxi at truecenter
    # if lin_gen:
    #     l "girl"
    # else:
    #     l "boy"

    data "if this is your first time playing"
    data "than here is some simple questions, you'll get answers to"
    menu ask_question:
        "fights?":
            data "heres a pratice fight"
            jump fight
        data "Any questions before we begin?"
        "game mechanics?":
            data "you can find out by going to the 'instrcutions' menu" with dissolve 
            jump ask_question    
        "charecters":
            stop music
            data "the list of datable OS'es include:" 
            play music windows loop
            data "Windows" with dissolve 
            stop music 
            play music linux loop
            data "Linux" with dissolve 
            stop music 
            play music mac loop
            data "MacOS" with dissolve 
            stop music 
            play music android loop
            data "Android" with dissolve 
            stop music
            play music amiga loop
            show holdamiga at truecenter
            data "Amiga" with dissolve 
            stop music
            hide holdamiga
            play music unix loop
            data "Unix" with dissolve       
            play music redstar loop
            show redstar
            data "Redstar" with dissolve 
            stop music
            hide redstar
            play music templeos loop
            show holdtemp
            data "TempleOS" with dissolve 
            hide holdtemp
            stop music
            play music dos loop
            data "DOS" with dissolve
            play music bsd loop
            data "BSD" with dissolve 
            stop music
            
            data "BEOS" with dissolve 
            stop music 
            play music haiku loop
            data "Haiku" with dissolve 
            stop music
            play music maintheme2
        
            jump ask_question 
        "Begin game": 
            play audio startgame
            jump opening_park
    


    
    