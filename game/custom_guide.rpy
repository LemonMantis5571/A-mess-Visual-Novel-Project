label guide:
    scene bg blank
    stop music fadeout 1.0
    play music "audio/chapter1_home.mp3" fadein 1.0 volume 0.2
    scene bg guide with pixellate
    show guide at left

    guide "You are in World I: Frutiger Aero, where unfinished songs make the school repeat itself."
    guide "You do not progress by listening passively anymore."
    guide "Each route advances when you clear the rhythm charts attached to that character."
    guide "The default lane keys are D, F, J and K."
    guide "You can also tap the lane buttons on screen."

    menu:
        "How do I progress?":
            guide "Meet Nuria first. Clear Animal in Me to unlock Tamy and Nuria's second chart."
            guide "Clear both charts for a character to finish that route."
            guide "When both routes are complete, the classroom reaches its ending."
            guide "The music room lets you preview tracks and practice every unlocked chart."
            jump guide

        "What counts as a clear?":
            guide "You need at least a C grade."
            guide "Perfect and Good hits raise score and build combo."
            guide "A run with too many misses will usually fall below C, so use the timing text to adjust."
            guide "Your best score, grade, and max combo are saved in the music room."
            jump guide

        "What is the history screen for?":
            guide "History keeps the dialogue you have already read, newest lines at the bottom."
            guide "Use it to revisit the clues between a character's songs before choosing your next chart."
            jump guide

        "Back":
            hide guide
            jump class_hub
