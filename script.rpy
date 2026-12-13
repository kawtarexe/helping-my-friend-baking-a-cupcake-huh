
# ==================================================
# AZUKI'S CUPCAKE GAME
# MAIN SCRIPT
# ==================================================


# ==================================================
# 1. CHARACTERS & VARIABLES
# ==================================================

define config.default_text_cps = 35

define mc = Character(
    "You",
    color="#000000",
    what_color="#000000"
)

define azuki = Character(
    "Azuki",
    color="#FF9B42"
)


# Kitchen items

default found_recipe = False
default found_mixer = False


# Questions already asked

default asked_weird_placement = False
default asked_cupcakes = False
default asked_plushie = False


# Bedroom exploration

default explored_big_plushie = False
default explored_desk = False
default explored_bed = False


# Cupcake progress

default cupcake_baking = False
default cupcake_ready = False


# ==================================================
# 2. IMAGES
# ==================================================

image phone = "images/phone.png"

image bg_room = "images/bg_room.png"
image bg_bedroom = "images/bg_bedroom.png"


# Azuki sprites

image azuki normal = "images/azuki_normal.png"
image azuki happy = "images/azuki_happy.png"
image azuki angry = "images/azuki_angry.png"
image azuki crying = "images/azuki_crying.png"


# Kitchen clickable objects

image clickable_fridge = "images/clickable_fridge.png"
image clickable_oven = "images/clickable_oven.png"


# Bedroom clickable objects

image clickable_big_plushie = "images/clickable_big_plushie.png"
image clickable_desk = "images/clickable_desk.png"
image clickable_bed = "images/clickable_bed.png"


# Items

image mixer = "images/mixer.png"
image bowl = "images/bowl.png"
image recipe = "images/recipe.png"
image plushie = "images/plushie.png"
image heart = "images/heart.png"


# ==================================================
# 3. PHONE ANIMATIONS
# ==================================================

transform phone_normal:
    xalign 0.5
    yalign 0.60


transform phone_annoyed:
    xalign 0.5
    yalign 0.60

    linear 0.05 xoffset -4
    linear 0.05 xoffset 4
    linear 0.05 xoffset -3
    linear 0.05 xoffset 3
    linear 0.05 xoffset 0


transform phone_angry:
    xalign 0.5
    yalign 0.60

    linear 0.04 xoffset -9
    linear 0.04 xoffset 9
    linear 0.04 xoffset -9
    linear 0.04 xoffset 9
    linear 0.04 xoffset -5
    linear 0.04 xoffset 5
    linear 0.04 xoffset 0


transform phone_shy:
    xalign 0.5
    yalign 0.60

    ease 0.2 yoffset -7
    ease 0.2 yoffset 0


transform phone_soft:
    xalign 0.5
    yalign 0.60

    ease 0.8 yoffset -3
    ease 0.8 yoffset 3
    repeat


# ==================================================
# 4. AZUKI ANIMATIONS
# ==================================================

transform azuki_center:
    subpixel True
    xalign 0.5
    yalign 0.55
    xanchor 0.5
    yanchor 0.5
    zoom 1.1


# Gentle shaking WITHOUT resizing

transform gentle_shake:
    subpixel True
    xoffset 0

    ease 0.18 xoffset -1.5
    ease 0.18 xoffset 1.5
    ease 0.18 xoffset -1
    ease 0.18 xoffset 1
    ease 0.18 xoffset 0

    repeat


# Azuki slowly sneaks closer

transform azuki_sneak_close:
    subpixel True
    xalign 0.5
    yalign 0.55
    xanchor 0.5
    yanchor 0.5
    zoom 1.1

    ease 2.5 zoom 1.16


# Azuki snaps back

transform azuki_snap_back:
    subpixel True
    xalign 0.5
    yalign 0.55
    xanchor 0.5
    yanchor 0.5
    zoom 1.16

    ease 0.12 zoom 1.1


# Azuki runs away

transform azuki_dash_left:
    subpixel True
    xalign 0.5
    yalign 0.55
    xanchor 0.5
    yanchor 0.5
    zoom 1.1

    linear 0.3 xalign -0.6


# Azuki slowly returns

transform azuki_slow_return:
    subpixel True
    xalign -0.6
    yalign 0.55
    xanchor 0.5
    yanchor 0.5
    zoom 1.1

    linear 2.5 xalign 0.5


# ==================================================
# 5. SCREEN EFFECTS
# ==================================================

transform kitchen_shake:
    xoffset 0

    linear 0.04 xoffset -3
    linear 0.04 xoffset 3
    linear 0.04 xoffset -4
    linear 0.04 xoffset 4
    linear 0.04 xoffset -2
    linear 0.04 xoffset 2
    linear 0.04 xoffset 0


# ==================================================
# 6. SCREENS
# ==================================================


# Phone reaction

screen phone_reaction(animation):

    tag phone_reaction

    add "phone" at animation


# Incoming phone call

screen answer_phone():

    modal True

    on "show" action Hide("quick_menu")
    on "hide" action Show("quick_menu")

    add "phone" at phone_normal

    text "INCOMING CALL":
        xalign 0.5
        yalign 0.16
        color "#FFFFFF"
        size 30

    text "AZUKI":
        xalign 0.5
        yalign 0.26
        color "#FF9B42"
        size 26

    textbutton "TAP TO ANSWER":
        xalign 0.5
        yalign 0.88
        text_color "#FFFFFF"
        text_hover_color "#FF9B42"
        text_size 24
        action Return()


# Item discovery screen

screen found_item(item):

    modal True

    add Solid("#00000099")

    add item:
        xalign 0.5
        yalign 0.45

    textbutton "Continue":
        xalign 0.5
        yalign 0.88
        text_size 28
        text_color "#FFFFFF"
        text_hover_color "#FF9B42"
        action Return()


# Kitchen interaction

screen kitchen_interact():

    modal True

    imagebutton:
        idle Solid("#00000000", xysize=(config.screen_width, config.screen_height))
        hover "clickable_fridge"
        focus_mask "clickable_fridge"
        xpos 0
        ypos 0
        action Return("fridge")

    imagebutton:
        idle Solid("#00000000", xysize=(config.screen_width, config.screen_height))
        hover "clickable_oven"
        focus_mask "clickable_oven"
        xpos 0
        ypos 0
        action Return("oven")


# Bedroom interaction

screen bedroom_interact():

    modal True

    # Big plushie

    if not explored_big_plushie:

        imagebutton:
            idle Solid("#00000000", xysize=(config.screen_width, config.screen_height))
            hover "clickable_big_plushie"
            focus_mask "clickable_big_plushie"
            xpos 0
            ypos 0
            action Return("big_plushie")


    # Desk

    if not explored_desk:

        imagebutton:
            idle Solid("#00000000", xysize=(config.screen_width, config.screen_height))
            hover "clickable_desk"
            focus_mask "clickable_desk"
            xpos 0
            ypos 0
            action Return("desk")


    # Bed

    if not explored_bed:

        imagebutton:
            idle Solid("#00000000", xysize=(config.screen_width, config.screen_height))
            hover "clickable_bed"
            focus_mask "clickable_bed"
            xpos 0
            ypos 0
            action Return("bed")


# ==================================================
# 7. GAME START
# ==================================================

label start:

    $ preferences.text_cps = 35

    scene black

    "..."

    play sound "audio/a-phone-ringing.mp3" loop

    "BZZZT... BZZZT..."

    "Your phone starts vibrating."

    "Azuki."

    "Of course."

    "BZZZT... BZZZT..."

    "You should probably answer."

    call screen answer_phone

    stop sound fadeout 0.7

    jump phone_conversation


# ==================================================
# 8. PHONE CONVERSATION
# ==================================================

label phone_conversation:

    show screen phone_reaction(phone_normal)

    azuki "Heyy"

    mc "Hello?"

    azuki "Okay, thank God. I thought you were asleep."

    mc "Well, I was."

    azuki "Wow."

    "It was pretty obvious that she was busy with something. You could hear her moving things around in the background."

    mc "So what do you want, Azuki?"

    azuki "Wow. Can't I call my friend?"

    mc "You usually don't."

    azuki "Okay, rude."

    azuki "Anyway, are you busy?"

    mc "For now, no. Why?"

    azuki "Sooo..."

    "You hear her clear her throat before speaking again."

    azuki "Can you help me with something?"

    mc "Ugh. You're so suspicious."

    mc "So what do you want me to help with?"

    azuki "I want you to help me bake cupcakes."

    azuki "And before you think of anything! I know how to bake."

    pause 0.9

    show screen phone_reaction(phone_soft)

    azuki "I just don't like being alone, okay?"

    "You can hear her sigh. She sounds a little embarrassed about what she just said."

    mc "..."

    azuki "Is that a yes?"

    "Yeah, she'd probably be sad if you refused, so you sigh and answer quickly."

    mc "Yeah, I don't have anything to do, so I'm coming over."

    azuki "!!"

    azuki "Wait, wait, wait, waitttt."

    show screen phone_reaction(phone_annoyed)

    azuki "I mean, you can come over just to help me, hmph."

    "It's kind of adorable how hard she's trying to hide her excitement."

    mc "Yeah, yeah, sure."

    mc "Anyway, I'm coming right now. Wait for me."

    azuki "Mhm, okie okie!"

    hide screen phone_reaction

    scene bg_room
    with fade

    play music "audio/song.wav" fadein 2.0 volume 0.20

    show azuki normal at azuki_center
    with dissolve

    azuki "Welcome..."

    show azuki angry at azuki_center
    with dissolve

    azuki "You came late, though, but it's fine, I guess."

    show azuki happy at azuki_center
    with dissolve

    azuki "Anyway, let's get started, nehehehe-"

    show azuki angry at azuki_center
    with dissolve

    pause 1

    azuki "You know how to bake cupcakes, right?"

    menu:

        "Pff, of course":

            mc "Me? Of course I know. Easy peasy."

            show azuki happy at azuki_center
            with dissolve

            azuki "Good, good! I knew I was good at choosing people to help me."

            "She says with a big, proud smile on her face."

            "Nehehe, silly."

            "Huh, when did I start laughing like her?"

    show azuki normal at azuki_center
    with dissolve

    azuki "So yeah, uhm..."

    "She looks like she's thinking about something."

    azuki "I think I need to go use the bathroom, so..."

    azuki "Go ahead and start! Bye bye!!!"

    # Azuki runs away

    show azuki normal at azuki_dash_left
    with None

    pause 0.35

    hide azuki

    # Kitchen shake

    show bg_room at kitchen_shake
    with None

    pause 0.3

    scene bg_room

    mc "...What the hell?"

    mc "Uh..."

    pause 1

    "Yeah, she actually ran away and left me alone in the kitchen."

    "Wow."

    "Looks like I need to find the ingredients and stuff."

    jump kitchen_explore


# ==================================================
# 9. KITCHEN EXPLORATION
# ==================================================

label kitchen_explore:

    scene bg_room

    if not found_recipe and not found_mixer:

        "You look around the kitchen."
        "Maybe there's something useful here."

    elif found_recipe and not found_mixer:

        "You still need to find something else."

    elif found_mixer and not found_recipe:

        "There must be something else around here."

    call screen kitchen_interact

    if _return == "fridge":

        jump fridge_event

    elif _return == "oven":

        jump oven_event

    jump kitchen_explore


# ==================================================
# 10. FRIDGE EVENT
# ==================================================

label fridge_event:

    if found_recipe:

        mc "I've already checked the fridge."

        jump kitchen_explore

    mc "Let's see what's in here."

    "You open the fridge."

    mc "..."

    mc "Why is there a cupcake recipe stuck in here?"

    "You carefully take it out."

    $ found_recipe = True

    play sound "audio/deltarune-item.mp3"

    call screen found_item("recipe")

    mc "Huh. Guess this is important."

    "You put the recipe somewhere safe."

    jump check_kitchen_progress


# ==================================================
# 11. OVEN EVENT
# ==================================================

label oven_event:

    # Finding the mixer

    if not found_mixer:

        mc "What's inside the oven?"

        "You open it."

        mc "..."

        mc "Why is there a mixer in here?"

        "You take the mixer out."

        $ found_mixer = True

        play sound "audio/deltarune-item.mp3"

        call screen found_item("mixer")

        mc "How did this even get here?"

        "You put the mixer somewhere safe."

        jump check_kitchen_progress


    # Checking the finished cupcake

    elif cupcake_baking and cupcake_ready:

        jump cupcake_finished


    # Cupcake is still baking

    elif cupcake_baking:

        mc "The cupcake is still baking."

        "Probably shouldn't keep opening the oven."

        jump kitchen_explore


    else:

        mc "I've already checked the oven."

        jump kitchen_explore


# ==================================================
# 12. CHECK KITCHEN PROGRESS
# ==================================================

label check_kitchen_progress:

    if found_recipe and found_mixer:

        jump azuki_returns

    else:

        jump kitchen_explore


# ==================================================
# 13. AZUKI RETURNS
# ==================================================

label azuki_returns:

    scene bg_room

    pause 0.8

    "..."

    "You hear footsteps coming from the hallway."

    pause 0.8

    "Someone slowly approaches."

    show azuki crying at azuki_slow_return
    with None

    pause 2.5

    azuki "..."

    mc "..."

    mc "Azuki?"

    azuki "Uhm..."

    azuki "Don't laugh."

    mc "What?"

    azuki "I..."

    azuki "I think I threw my phone into the toilet by mistake."

    mc "..."

    mc "YOU WHAT?"

    show azuki angry at azuki_center
    with dissolve

    azuki "I DIDN'T MEAN TO!"

    mc "HOW DO YOU EVEN DO THAT?!"

    azuki "I was trying to put it somewhere and..."

    azuki "It just slipped!"

    mc "..."

    mc "So that's why you disappeared for too long."

    azuki "Mhm..."

    "She looks absolutely devastated."

    mc "..."

    mc "Well, at least you're back."

    azuki "That's not helping..."

    mc "Okay, okay."

    mc "Come on. We still have cupcakes to make."

    azuki "..."

    mc "Even though I have a lot of questions about this whole situation."

    azuki "It's better not to ask much."

    show azuki normal at azuki_center
    with dissolve

    azuki "AHEM"

    jump after_azuki_returns


# ==================================================
# 14. AFTER AZUKI RETURNS
# ==================================================

label after_azuki_returns:

    "You look at the recipe and then at the mixer."

    mc "Okay. I think we have everything."

    azuki "Mhm..."

    "Well, this is going to be a long afternoon."

    mc "So, uh, we only have the mixer and the recipe. Where are the ingredients?"

    show azuki happy at azuki_center
    with dissolve

    azuki "In the fridge, silly!"

    mc "There's nothing but candies in there."

    show azuki angry at azuki_center
    with dissolve

    azuki "..."

    pause 1

    "She looks around the kitchen and then looks back at you."

    "Then she walks to the fridge to open it."

    play sound "audio/deltarune-item.mp3"

    call screen found_item("plushie")

    mc "What the hell!!!"

    mc "Why do you have a plushie in the fridge???"

    show azuki normal at azuki_center

    azuki "Duhh, I forgot to take it out before I put the recipe in there."

    mc "???"

    azuki "Anyway, here's the egg and, uh, milk and sugar and flour and butter and spoon and cream-"

    mc "Okay, okay, I get it. Enough talking."

    pause 1

    "We take a lot of time just to take the whole ingredients out of the fridge and put them on the table."

    mc "So, everything's ready...?"

    mc "Oh yeah, we need the bowl too. That's it."

    azuki "Uh, wait. Let me search for it."

    "She looks around again before laughing and pointing under the table."

    show azuki happy at azuki_center

    azuki "Guess what's under the table, nehehe."

    mc "God, why is your whole kitchen..."

    pause 1

    mc "IS A MESS?"

    "She giggles and then takes the bowl out from under the table and puts it in front of me on the table."

    azuki "Wait until you see the rest of my house, nehehe."

    play sound "audio/deltarune-item.mp3"

    call screen found_item("bowl")

    mc "Okay, okay. Let's start baking the cupcakes."

    azuki "Yeah."

    pause 1

    azuki "You mean YOU bake the cupcakes."

    mc "Dude, you literally said you know how to bake cupcakes on the phone."

    show azuki normal at azuki_center

    azuki "Me??!!!"

    pause 1

    azuki "Nope, I never said that. Now go ahead and start baking."

    "There was no way she could pull that trick on me."

    "But it's fine, I guess I can still eat the cupcakes after I bake them."

    mc "Fine, fine. I will bake them for you."

    show azuki angry at azuki_center, gentle_shake

    azuki "HEY!!"

    pause 0.5

    azuki "I said I know how to bake them, hmph."

    azuki "Just go bake and shut up!!"

    mc "Rude!"

    "Then I just sigh, take the bowl, break the eggs, and mix everything together with the mixer."

    # Azuki slowly sneaks closer

    show azuki normal at azuki_sneak_close
    with None

    "You focus on the recipe and bake the cupcakes perfectly."

    "I mean, we're gonna eat it after all, so it better be good."

    pause 2

    mc "Wait... where's the sugar?"

    # Azuki snaps back

    show azuki angry at azuki_snap_back
    with None

    pause 0.2

    mc "..."

    azuki "I don't know-"

    show azuki angry at azuki_center, gentle_shake
    with None

    azuki "I-I"

    pause 0.2

    azuki "I mean, it's over there in the fridge too."

    pause 0.1

    azuki "I guess."

    mc "Uh... okay, thank you."

    "I can see her in the corner of my eyes, just looking at me mixing the ingredients as her tails sway back and forth."

    "Awhhh. Adorable."

    show azuki normal at azuki_center

    azuki "Ahm ahm..."

    mc "What?"

    azuki "I think my kindness will make me help you with mixing."

    azuki "Give me the mixer!"

    mc "Woah, woah, okay, okay. Just calm down?"

    "She takes the mixer from me and starts mixing the ingredients herself as I'm watching."

    "There was only the sound of the mixer for a while."

    "So I had to break the silence, which was embarrassing for me at least."


    # ==================================================
    # 15. THREE QUESTIONS
    # ==================================================

    while not (asked_weird_placement and asked_cupcakes and asked_plushie):

        menu:

            "What do you want to ask Azuki?"

            "Ask about the weird placement of stuff" if not asked_weird_placement:

                $ asked_weird_placement = True

                mc "So uh, why was the mixer in the oven and the recipe in the fridge?"

                azuki "..."

                show azuki angry at azuki_center
                with dissolve

                azuki "I was too lazy to put them in their actual places, okay?"

                azuki "I just put them in the closest places I could find."

                "I just groan in response. She can't be serious, I swear."

                mc "Wow..."

                show azuki normal at azuki_center
                with dissolve


            "Ask why she wanted to bake cupcakes" if not asked_cupcakes:

                $ asked_cupcakes = True

                show azuki normal at azuki_center

                mc "By the way, why cupcakes specifically?"

                azuki "What do you mean?"

                mc "I mean, you could've asked me to make literally anything else."

                "She looks around as if thinking before giving me an answer."

                azuki "Because cupcakes are cute."

                mc "That's your entire reasoning?"

                azuki "Yep."

                mc "Incredible."


            "Ask about the plushie in the fridge" if not asked_plushie:

                $ asked_plushie = True

                show azuki normal at azuki_center

                mc "Also, why was there a plushie in the fridge?"

                azuki "..."

                azuki "It was getting warm."

                mc "It's a plushie."

                azuki "And?"

                mc "You cannot be serious."

                azuki "Well, it's cold now."

                mc "I hate it here."


    # ==================================================
    # 16. FINISHING THE MIXTURE
    # ==================================================

    show azuki happy at azuki_center
    with dissolve

    "Azuki smiles as she gives the mixture a few final stirs."

    "She finally turns the mixer off and puts it down."

    azuki "Okay! Done!"

    mc "Finally."

    azuki "Hey! It didn't take THAT long."

    mc "Sure..."

    "She reaches for a heart-shaped baking mold sitting on the kitchen counter."

    "Which was so cute."

    # Heart-shaped mold discovery

    play sound "audio/deltarune-item.mp3"

    call screen found_item("heart")

    "Azuki places the heart-shaped mold on the table."

    mc "Wait, you actually own a heart-shaped mold?"

    azuki "Mhm! Isn't it cute?"

    mc "I guess..."

    azuki "HEY. It IS cute."

    show azuki normal at azuki_center
    with dissolve

    "She carefully picks up the mixing bowl."

    "Then she starts pouring the batter into the heart-shaped mold."

    "The batter slowly fills the little heart-shaped space."

    mc "You know, I didn't expect this to be so organized."

    azuki "What do you mean?"

    mc "Your kitchen is literally a disaster."

    azuki "..."

    show azuki angry at azuki_center
    with dissolve

    azuki "Let's just focus on the cupcake."

    "She gives the mold a little shake to spread the batter evenly."

    azuki "There we go!"

    mc "So... now what?"

    azuki "Now we put it in the oven!"

    mc "Finally. Something I actually understand."

    azuki "Hehehe."

    "Azuki carefully picks up the mold and heads towards the oven."

    show azuki normal at azuki_center
    with dissolve

    azuki "Come on! Help me with this."

    mc "Wait, I thought I was doing everything?"

    azuki "Well, I'm helping now, aren't I?"

    "I just chuckle at what she just said."

    "Like HER helping? No way."

    mc "Barely."

    show azuki angry at azuki_center
    with dissolve

    azuki "I HEARD THAT!"

    "And like that, we sit in another awkward silence."

    show azuki happy at azuki_center
    with dissolve

    azuki "Mhm! Since the cupcake will take a while to bake..."

    azuki "What about going to my room?"

    "Wow. Another messy room to go."

    "I'm not complaining though, at least her house is so clean."

    mc "Yeah, sure. Why not?"

    show azuki angry at azuki_center
    with dissolve

    azuki "FOLLOW MEEEEEEEEEEEEEE!"

    "She takes the cupcake mold and carefully puts it inside the oven."

    "After setting the timer, she turns around and looks at you."

    azuki "Okay! Let's go!"

    mc "You know, you could just walk normally."

    azuki "Nope!"

    "And off she goes."

    mc "..."

    mc "What a strange person."

    jump bedroom_arrival


# ==================================================
# 17. BEDROOM ARRIVAL
# ==================================================

label bedroom_arrival:

    scene bg_bedroom
    with fade

    show azuki happy at azuki_center
    with dissolve

    azuki "TADAAAA!"

    mc "..."

    mc "Oh."

    "You look around her bedroom."

    "It's actually pretty cozy."

    "A little messy, sure, but nothing compared to the kitchen."

    mc "So this is your room."

    azuki "Mhm! My very own kingdom!"

    mc "Kingdom?"

    azuki "Yep!"

    azuki "And you're my guest."

    mc "Should I be honored?"

    azuki "Very."

    "She says that with a completely serious expression."

    pause 0.5

    mc "..."

    mc "So what are we supposed to do here?"

    show azuki normal at azuki_center
    with dissolve

    azuki "Uhhh..."

    azuki "I don't know."

    mc "You brought me here."

    azuki "AND?"

    mc "Nothing. Nothing."

    "She giggles."

    "awh kinda cute"

    azuki "Well, we have time until the cupcake is ready!"

    azuki "You can look around if you want."

    mc "Are you sure?"

    azuki "Of course!"

    azuki "Just don't break anything."

    mc "I wasn't planning to."

    azuki "Good."

    "You take another look around the room."

    "There are a few things that catch your attention."

    mc "Hmm..."

    mc "Where should I look first?"

    jump bedroom_explore


# ==================================================
# 18. BEDROOM EXPLORATION
# ==================================================

label bedroom_explore:

    # If all three objects have been explored,
    # the player can finally leave.

    if explored_big_plushie and explored_desk and explored_bed:

        jump bedroom_explore_complete

    scene bg_bedroom

    call screen bedroom_interact

    if _return == "big_plushie":

        jump bedroom_plushie_event

    elif _return == "desk":

        jump bedroom_desk_event

    elif _return == "bed":

        jump bedroom_bed_event

    jump bedroom_explore


# ==================================================
# 19. BIG PLUSHIE EVENT
# ==================================================

label bedroom_plushie_event:

    $ explored_big_plushie = True

    show azuki normal at azuki_center
    with dissolve

    "Your attention lands on a ridiculously big plushie."

    mc "..."

    mc "Okay, hold on."

    mc "WHY IS THIS THING SO BIG?"

    show azuki happy at azuki_center
    with dissolve

    azuki "NEHEHEHE!"

    azuki "Cute, isn't it?!"

    mc "It's literally bigger than me."

    azuki "That's the point!"

    mc "What's the point?"

    azuki "It's a very good pillow."

    mc "You use it as a pillow?"

    azuki "Sometimes!"

    "She walks over to the plushie and gives it a little pat."

    play sound "audio/sqek.mp3"

    azuki "Look at it. It's so soft."

    mc "You seem pretty attached to it"

    show azuki normal at azuki_center
    with dissolve

    azuki "..."

    azuki "Maybe."

    mc "Aww. Did you name it?"

    show azuki angry at azuki_center
    with dissolve

    azuki "WHAT?"

    azuki "No!"

    mc "I didn't even say anything bad."

    azuki "You were going to make fun of me!"

    mc "I was just asking!"

    azuki "..."

    show azuki happy at azuki_center
    with dissolve

    azuki "Okay, fine."

    azuki "Its name is Mochi."

    mc "Mochi?"

    azuki "Mhm!"

    mc "That's actually a pretty cute name."

    azuki "I KNOW!"

    "She looks way too proud of herself."

    mc "and what does your Mochi do?"

    azuki "a lot of things"

    mc "Oh?"

    azuki "he's my professional room guardian"

    mc "woooooooow and what does it guard?"

    azuki "My snacks"

    mc "..."

    "yo what did I even expect"

    mc "Very important work"

    azuki "Exactly."

    mc "Does it get paid?"

    show azuki happy at azuki_center
    with dissolve

    azuki "Of course!"

    mc "With what?"

    azuki "Head pats."

    mc "..."

    mc "I need a job like that"

    "she chuckle to herself and point at me"

    azuki "Sorry The position is already taken"

    "Wow. Unemployment."

    jump bedroom_explore


# ==================================================
# 20. DESK EVENT
# ==================================================

label bedroom_desk_event:

    $ explored_desk = True

    show azuki normal at azuki_center

    "You walk over to her desk."

    mc "Hmm..."

    mc "What's all this?"

    "There are notebooks, random papers, and a few things scattered across the desk."

    mc "Do you actually use this thing?"

    show azuki angry at azuki_center
    with dissolve

    azuki "EXCUSE ME?"

    azuki "Of course I do!"

    mc "Then why does it look like this?"

    azuki "It's organized."

    mc "..."

    mc "Where?"

    azuki "In my head."

    mc "That explains everything."

    show azuki normal at azuki_center
    with dissolve

    "You notice a little notebook among the mess."

    mc "What's this notebook?"

    azuki "OH!"

    show azuki angry at azuki_center
    with dissolve

    azuki "Don't touch that!"

    mc "Whoa, okay."

    "She quickly takes the notebook and places it somewhere else."

    mc "What's in it?"

    azuki "Nothing."

    mc "Nothing?"

    azuki "Yep."

    mc "Then why are you hiding it?"

    azuki "BECAUSE IT'S NOTHING."

    "Yeah. That definitely makes sense."

    pause 0.5

    show azuki normal at azuki_center
    with dissolve

    azuki "It's just some random stuff I write down."

    mc "Like what?"

    azuki "Ideas."

    mc "Ideas for what?"

    azuki "Things!"

    mc "Very informative."

    azuki "Thank you."

    "She gives you a proud little smile."

    mc "You know, you could just say it's your diary."

    show azuki angry at azuki_center
    with dissolve

    azuki "IT'S NOT A DIARY!"

    mc "I didn't say it was."

    azuki "..."

    azuki "Hmph."

    mc "So it's a diary."

    azuki "I'M GOING TO THROW YOU OUT."

    mc "Okay, okay!"
    
    "I take few steps away to save my dear life just to notice another thing"

    "anime figure?"

    mc "woah you also own anime figures"

    mc "it adorable"

    show azuki normal at azuki_center
    with dissolve

    "I look up to her just to find her still mad wow- what did i do wrong this time"

    azuki "its NOT anime figure"

    azuki "its a vocaloid character figure"

    azuki "and her name is miku"

    "she was talking as if I was the most stupid human alive for not knowing the character"

    "poor me"

    mc "yeah yeah sorry for not knowing your ai singing character"

    show azuki angry at azuki_center
    with dissolve

    azuki "SHE IS NOT AI"

    mc "Yo chill its just a character"

    mc "not even real jeez"

    azuki "shut up!!"

    "yeah I better stop pissing her off"

    jump bedroom_explore


# ==================================================
# 21. BED EVENT
# ==================================================

label bedroom_bed_event:

    $ explored_bed = True

    show azuki normal at azuki_center

    "You turn your attention towards her bed."

    mc "So..."

    mc "This is where you sleep?"

    azuki "No."

    mc "..."

    mc "What?"

    show azuki happy at azuki_center
    with dissolve

    azuki "I sleep in the kitchen."

    mc "..."

    mc "Right."

    azuki "Nehehehehe!"

    mc "You're so annoying."

    azuki "I KNOW!"

    "You look at the bed again."

    mc "It looks pretty comfortable, actually."

    show azuki angry at azuki_center
    with dissolve

    azuki "Mhm!"

    azuki "It's my favorite place."

    mc "More than your giant plushie?"

    azuki "..."

    azuki "Don't make me choose."

    mc "Wow. Tough decision."

    azuki "Very."

    pause 0.5

    "Azuki suddenly sits down on the edge of her bed."

    azuki "Sometimes I just stay here when I don't feel like doing anything."

    mc "So... every day?"

    show azuki normal at azuki_center
    with dissolve

    azuki "HEY!"

    mc "What? I'm just saying."

    azuki "You're supposed to be nice to your host!"

    mc "Sorry, your majesty."

    azuki "Better."

    "She giggles and lightly pats the space beside her."

    azuki "It's comfy, though."

    mc "I can tell."

    azuki "You can sit down if you want."

    mc "Maybe later."

    azuki "Your loss!"

    pause 0.5

    mc "Wait."

    mc "Do you actually make your bed every morning?"

    azuki "..."

    azuki "Next question."

    mc "I knew it."

    azuki "I'M NOT ANSWERING THAT."

    mc "So that's a no."

    azuki "..."

    "She looks away."

    "Yeah. That's definitely a no."

    jump bedroom_explore


# ==================================================
# 22. BEDROOM EXPLORATION COMPLETE
# ==================================================

label bedroom_explore_complete:

    scene bg_bedroom

    show azuki happy at azuki_center
    with dissolve

    "You finish looking around the room."

    azuki "Soooo?"

    azuki "What do you think?"

    mc "You really have a lot of stuff."

    azuki "That's a compliment, right?"

    mc "Sure."

    azuki "YAY!"

    pause 0.5

    show azuki normal at azuki_center

    "You glance around the room one last time."

    mc "Well, I think I've seen everything."

    azuki "Mhm!"

    pause 0.5

    "Suddenly, Azuki seems to remember something."

    show azuki angry at azuki_center
    with dissolve

    azuki "..."

    azuki "WAIT."

    mc "What?"

    azuki "THE CUPCAKE."

    mc "..."

    mc "WHAT ABOUT IT?"

    azuki "IT'S BEEN IN THE OVEN!"

    mc "Yes, Azuki. That's generally what happens when you bake something."

    show azuki crying at azuki_center
    with dissolve

    azuki "NO, I MEAN WE SHOULD CHECK IT!"

    mc "Oh."

    mc "Right."

    "You almost forgot about the whole reason you came here."

    "Almost."

    azuki "COME ONNN!"

    "She quickly rushes towards the door."

    mc "Hey! Wait for me!"

    jump return_to_kitchen


# ==================================================
# 23. RETURN TO KITCHEN
# ==================================================

label return_to_kitchen:

    scene bg_room
    with fade

    show azuki normal at azuki_center
    with dissolve

    "You both return to the kitchen."

    "The kitchen looks exactly as you left it."

    mc "Well, nothing exploded."

    azuki "Yet."

    mc "..."

    mc "YET?"

    show azuki happy at azuki_center
    with dissolve

    azuki "NEHEHEHE!"

    mc "Please don't say things like that."

    "You look towards the oven."

    mc "Anyway, let's check on our cupcake."

    azuki "MHM!"

    "She nods excitedly."

    "You approach the oven."

    "You reach for the handle."

    mc "Ready?"

    azuki "READY!"

    "You open the oven."

    jump cupcake_finished


# ==================================================
# 24. CUPCAKE FINISHED
# ==================================================

label cupcake_finished:

    $ cupcake_ready = True

    scene bg_room

    show azuki normal at azuki_center
    with dissolve

    pause 0.8

    "..."

    mc "Oh."

    azuki "OH?"

    mc "IT ACTUALLY WORKED."

    show azuki happy at azuki_center
    with dissolve

    azuki "IT DID?!"

    "You look inside the oven."

    play sound "audio/deltarune-item.mp3"

    call screen found_item("cupcake")

    "The little heart-shaped cupcake is finally baked."

    azuki "YAYYYYY!"

    "Azuki looks absolutely delighted."

    mc "Well, I guess we did a pretty good job."

    azuki "WE DID!"

    mc "Mostly me."

    show azuki angry at azuki_center
    with dissolve

    azuki "EXCUSE ME?!"

    mc "I'm just saying."

    azuki "I HELPED!"

    mc "You watched."

    azuki "THAT COUNTS!"

    mc "Sure it does."

    show azuki happy at azuki_center
    with dissolve

    azuki "Anyway!"

    azuki "Let's take it out!"

    "She carefully takes the cupcake out of the oven."

    "The kitchen fills with the sweet smell of freshly baked cake."

    mc "..."

    mc "Okay, that actually smells really good."

    azuki "RIGHT?!"

    "She proudly holds the little heart-shaped cupcake."

    azuki "LOOK AT IT!"

    mc "Yeah, yeah. I can see it."

    azuki "IT'S SO CUTE!"

    mc "You really like cute things, huh?"

    azuki "Obviously."

    pause 0.8

    "Azuki looks at you and smiles."

    azuki "Well..."

    azuki "Thank you for helping me today."

    mc "..."

    mc "Don't mention it."

    azuki "Hehehe."

    "And for once, she doesn't seem to have anything else to say."

    pause 1

    mc "So..."

    mc "When do we eat it?"

    show azuki angry at azuki_center
    with dissolve

    azuki "NOW!"

    mc "I KNEW IT."

    "And just like that, the two of you prepare to enjoy your cupcake"

    "..."

    "What a strange afternoon"

    "it was fun tho :3"

    return

