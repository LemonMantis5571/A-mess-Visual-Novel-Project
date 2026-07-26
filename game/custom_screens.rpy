# ──────────────────────────────────────
#  Status Box - Frutiger Aero palette
# ──────────────────────────────────────

transform status_fade_in:
    alpha 0.0
    easein 0.4 alpha 1.0

screen StatusBox:
    modal True

    frame:
        background "#064E6D66"
        xfill True
        yfill True

    frame:
        at status_fade_in
        background "#F3FFFCF2"
        xalign 0.5
        yalign 0.5
        xsize 1320
        ysize 760
        padding (40, 32)

        vbox:
            spacing 20

            text "Route Status" size 42 bold True color "#08A9C0"

            hbox:
                spacing 30

                # nuria card
                frame:
                    background "#D8FFF4EE"
                    xsize 580
                    ysize 280
                    padding (24, 20)

                    vbox:
                        spacing 8
                        text "Nuria" size 32 bold True color "#00A884"
                        text "Stage: [route_label('nuria')]" size 22 color "#3E7994"
                        null height 4
                        hbox:
                            spacing 16
                            vbox:
                                text "Confidence" size 16 color "#397A8B"
                                text "[confidence_nuria]" size 26 bold True color "#064A67"
                            vbox:
                                text "Friendship" size 16 color "#397A8B"
                                text "[friendship_nuria]" size 26 bold True color "#064A67"
                            vbox:
                                text "Tension" size 16 color "#397A8B"
                                text "[tension_nuria]" size 26 bold True color "#064A67"
                        null height 4
                        hbox:
                            spacing 10
                            text "Animal in Me" size 18 color "#397A8B"
                            text "[best_grade('nuria_animal')]" size 18 bold True color "#08A9C0"
                            text "Blackout" size 18 color "#397A8B"
                            text "[best_grade('nuria_blackout')]" size 18 bold True color "#08A9C0"

                # tamy card
                frame:
                    background "#E6F2FFFF"
                    xsize 580
                    ysize 280
                    padding (24, 20)

                    vbox:
                        spacing 8
                        text "Tamy" size 32 bold True color "#287BD0"
                        text "Stage: [route_label('tamy')]" size 22 color "#4F78A2"
                        null height 4
                        hbox:
                            spacing 16
                            vbox:
                                text "Confidence" size 16 color "#4A8097"
                                text "[confidence_tamy]" size 26 bold True color "#064A67"
                            vbox:
                                text "Friendship" size 16 color "#4A8097"
                                text "[friendship_tamy]" size 26 bold True color "#064A67"
                            vbox:
                                text "Tension" size 16 color "#4A8097"
                                text "[tension_tamy]" size 26 bold True color "#064A67"
                        null height 4
                        hbox:
                            spacing 10
                            text "Afterdark" size 18 color "#4A8097"
                            text "[best_grade('tamy_afterdark')]" size 18 bold True color "#08A9C0"
                            text "Homemage" size 18 color "#4A8097"
                            text "[best_grade('tamy_homemage')]" size 18 bold True color "#08A9C0"

            # music room summary
            frame:
                background "#D8FFF4EE"
                xfill True
                ysize 230
                padding (24, 20)

                vbox:
                    spacing 8
                    text "Music Room" size 28 bold True color "#08A9C0"
                    text "Unlocked tracks: [unlocked_track_count()] / [len(RHYTHM_SONGS)]" size 22 color "#064A67"
                    text "Selected track: [RHYTHM_SONGS[music_room_selected]['title']]" size 22 color "#3E7994"
                    text "Current goal: [chapter]" size 22 color "#064A67"
                    text "Clear charts with a C grade or higher to move the story." size 18 color "#397A8B"

            textbutton "Back":
                xalign 1.0
                text_size 24
                text_color "#08A9C0"
                text_hover_color "#F3D56B"
                action Return()
