label start:
    scene bg blank
    $ sync_music_progress()
    jump start_uni


label traveling:
    stop music fadeout 1.0
    scene bg blank with dissolve
    centered "*Monday morning.*"
    centered "*The first world arrives in glassy color and soft blue light.*"
    play music "audio/chapter1_home.mp3" fadein 1.0 volume 0.3
    scene bg class1 with slideawayleft
    character_name "If I miss first period again, Miss Isela is going to skin me alive."
    character_name "Everything looks cleaner than it should."
    character_name "Like the morning got filtered through plastic and water."
    centered "*You reach Lincoln and force yourself through the gate.*"
    jump lincoln


label lincoln:
    $ chapter = "World I: Frutiger Aero"

    scene bg class1 with dissolve
    play music "audio/chapter1_home.mp3" fadein 1.0 volume 0.3
    "The room is already full."
    scene bg class1_empty
    show isela at left
    Isela "Good morning, [character_name]. Late. Again."
    Isela "Sit down before I decide to count this as a speech."
    hide isela
    scene bg class1
    character_name "The whole room looks dipped in aqua light."
    character_name "Not quieter. Just smoother."
    character_name "Like every desk belongs to a cleaner world than mine."
    jump class_hub


label class_hub:
    $ sync_music_progress()
    if route_nuria_stage >= 3 and route_tamy_stage >= 3 and not ending_seen:
        jump class_ending

    scene bg class1
    play music "audio/chapter1_home.mp3" fadein 1.0 volume 0.3

    if not hub_intro_seen:
        character_name "The classroom is the first place that feels solid."
        character_name "Two unfinished songs hang over it like weather."
        character_name "If I want the world to stop repeating itself, I have to hear them through."
        $ hub_intro_seen = True

    "What do you want to do?"
    menu:
        "Talk to Nuria":
            jump nuria_route

        "Talk to Tamy":
            if tamy_unlocked:
                jump tamy_route
            else:
                scene bg class0
                show tamyt at left
                Tamy "Not yet."
                Tamy "You still sound like static."
                hide tamyt
                jump class_hub

        "Open music room":
            call screen music_room(in_game=True)
            if _return and _return not in ("__back__", True, False) and _return in RHYTHM_SONGS:
                $ selected_chart = _return
                call play_rhythm_song(selected_chart)
                $ store_last_result(selected_chart)
            jump class_hub

        "Status":
            call screen StatusBox
            jump class_hub

        "Guide":
            jump guide


label nuria_route:
    scene bg class1_empty

    if route_nuria_stage == 0:
        show nuria at right
        Nuria "You are the echo Talya warned me about."
        Nuria "Your footsteps arrive a half beat late."
        character_name "You can hear that?"
        Nuria "I can hear everything that tries to hide behind noise."
        Nuria "If you want to know me, keep up with mine."
        Nuria "The loud part is easy. The spaces are not."
        character_name "So I do not just listen?"
        Nuria "No. You stay."
        $ route_nuria_stage = 1
        hide nuria
        jump class_hub

    if route_nuria_stage == 1:
        show nuriat at right
        Nuria "First pulse. \"Animal in Me\"."
        Nuria "Do not fake confidence. Hit on time."
        hide nuriat
        call play_rhythm_song("nuria_animal")
        play music "audio/chapter1_home.mp3" fadein 0.6 volume 0.3
        $ result = _return
        $ store_last_result("nuria_animal")
        if result["cleared"]:
            scene bg class1_empty
            show nuria_blush at right
            Nuria "You did not chase the loud parts. You stayed through the gaps."
            Nuria "That is how I know you heard me."
            Nuria "I keep the distortion on because quiet gives people room to decide what I am."
            $ confidence_nuria += 4
            $ friendship_nuria += 3
            $ tension_nuria = max(0, tension_nuria - 1)
            $ route_nuria_stage = 2
            $ tamy_unlocked = True
            $ unlock_track("nuria_blackout")
            $ unlock_track("tamy_afterdark")
            show tamyt at left
            Tamy "You finished?"
            Tamy "Nuria does not usually let anyone past the first song."
            Tamy "I will listen to what you do with the second."
            hide tamyt
            hide nuria_blush
        else:
            scene bg class1_empty
            show nuria_angry at right
            Nuria "You heard the attack, not the pulse underneath."
            Nuria "That is not a failure. It is a map of what you missed."
            Nuria "Practice in the music room and come back with steadier hands."
            $ tension_nuria += 1
            hide nuria_angry
        jump class_hub

    if route_nuria_stage == 2:
        show nuriat at right
        Nuria "Second pulse. \"Blackout.\""
        Nuria "This is what I sound like before I say anything."
        Nuria "I make noise before anyone can decide what my silence means."
        hide nuriat
        call play_rhythm_song("nuria_blackout")
        play music "audio/chapter1_home.mp3" fadein 0.6 volume 0.3
        $ result = _return
        $ store_last_result("nuria_blackout")
        if result["cleared"]:
            scene bg class1_empty
            show nuria at right
            Nuria "There. Now you get it."
            Nuria "Loud is only the shell."
            Nuria "The part underneath is the reason I keep playing."
            Nuria "Tamy will talk to you now. Tell her I allowed it."
            $ confidence_nuria += 5
            $ friendship_nuria += 5
            $ tension_nuria = max(0, tension_nuria - 2)
            $ route_nuria_stage = 3
            hide nuria
        else:
            scene bg class1_empty
            show nuria_angry at right
            Nuria "You kept trying to fill the silence."
            Nuria "When your hands stop being afraid of empty space, come back."
            $ tension_nuria += 1
            hide nuria_angry
        jump class_hub

    show nuria at right
    Nuria "I already gave you both pieces."
    Nuria "Use the music room if you want a cleaner grade, but do not mistake a score for an answer."
    hide nuria
    jump class_hub


label tamy_route:
    scene bg class0

    if route_tamy_stage == 0:
        show tamyt at right
        Tamy "Nuria does not recommend people."
        Tamy "So either you impressed her or you are an elaborate mistake."
        Tamy "I do not like noise. I like precision, especially when the room goes quiet."
        Tamy "My first chart is \"Afterdark.\" Show me what you do with the gaps."
        $ route_tamy_stage = 1
        $ unlock_track("tamy_afterdark")
        hide tamyt
        jump class_hub

    if route_tamy_stage == 1:
        show tamyt at right
        Tamy "\"Afterdark.\""
        Tamy "Hold steady. Do not rush the gaps."
        hide tamyt
        call play_rhythm_song("tamy_afterdark")
        play music "audio/chapter1_home.mp3" fadein 0.6 volume 0.3
        $ result = _return
        $ store_last_result("tamy_afterdark")
        if result["cleared"]:
            scene bg class0
            show tamy at right
            Tamy "That was cleaner."
            Tamy "You did not panic when the chart left room."
            Tamy "People call that emptiness. It is where I decide whether to stay."
            $ confidence_tamy += 4
            $ friendship_tamy += 4
            $ tension_tamy = max(0, tension_tamy - 1)
            $ route_tamy_stage = 2
            $ unlock_track("tamy_homemage")
            hide tamy
        else:
            scene bg class0
            show tamyt at right
            Tamy "Too early. Too late. Too nervous."
            Tamy "Try again after practicing."
            $ tension_tamy += 1
            hide tamyt
        jump class_hub

    if route_tamy_stage == 2:
        show tamyt at right
        Tamy "\"Homemage.\""
        Tamy "It is not about a house. It is what I carry into a room so it can become one."
        Tamy "I do not put this one on for strangers."
        hide tamyt
        call play_rhythm_song("tamy_homemage")
        play music "audio/chapter1_home.mp3" fadein 0.6 volume 0.3
        $ result = _return
        $ store_last_result("tamy_homemage")
        if result["cleared"]:
            scene bg class0
            show tamy at right
            Tamy "You heard the place inside the pattern."
            Tamy "You are not a stranger now."
            Tamy "Maybe this class is less unbearable with you in it."
            $ confidence_tamy += 5
            $ friendship_tamy += 5
            $ tension_tamy = max(0, tension_tamy - 2)
            $ route_tamy_stage = 3
            hide tamy
        else:
            scene bg class0
            show tamyt at right
            Tamy "You missed the shape of it."
            Tamy "The notes are not a fence. They are a room. Practice before you ask again."
            $ tension_tamy += 1
            hide tamyt
        jump class_hub

    show tamy at right
    Tamy "We are good."
    Tamy "Improve your grades if you want, but the route is done."
    Tamy "If the world still sounds unfinished, that is not because I am hiding another song."
    hide tamy
    jump class_hub


label class_ending:
    $ ending_seen = True
    stop music fadeout 1.0
    scene bg class1 with dissolve
    play music "audio/chapter1_home.mp3" fadein 1.0 volume 0.3
    character_name "The room sounds different now."
    character_name "Not softer. Just less closed."
    character_name "The loop did not break because I won. It broke because they were heard."
    show nuria at right
    show tamy at left
    Nuria "You kept tempo."
    Tamy "And did not panic."
    Nuria "Do not make that face. I am still going to call you an echo."
    Tamy "You can call it whatever you want. The next world will still ask for proof."
    hide tamy
    hide nuria
    scene bg class1_empty
    show isela at left
    Isela "If all of you are finished having invisible emotional breakthroughs, open your notebooks."
    hide isela
    show secret at center with dissolve
    Talya "The first world heard you. That is enough to open the next door."
    character_name "Will I see you there?"
    Talya "If you keep listening."
    hide secret with dissolve
    character_name "Maybe this mess finally has a rhythm."
    return
