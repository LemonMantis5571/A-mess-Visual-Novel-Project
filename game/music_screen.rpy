# ──────────────────────────────────────
#  Music Room - consistent Frutiger Aero palette
# ──────────────────────────────────────

transform mr_bg_drift:
    subpixel True
    zoom 1.0
    xalign 0.5
    yalign 0.5

transform mr_panel_fade:
    alpha 0.0
    easein 0.35 alpha 1.0

transform mr_track_hover:
    xoffset 0
    easein 0.15 xoffset 8

transform mr_track_idle:
    xoffset 8
    easein 0.15 xoffset 0

transform mr_timer_pulse:
    alpha 0.7
    ease 0.6 alpha 1.0
    ease 0.6 alpha 0.7
    repeat


screen music_room(in_game=False):
    tag menu
    modal True
    on "show" action Function(open_music_room)
    on "hide" action Function(stop_preview_music)
    timer 0.1 action NullAction() repeat True

    $ song = selected_song()
    $ unlocked = track_unlocks.get(music_room_selected, False)
    $ result = track_results.get(music_room_selected, {})

    # animated background
    add Transform(song["background"], fit="contain", xysize=(1920, 1080)) at mr_bg_drift

    # translucent aqua overlay
    frame:
        background "#064E6D66"
        xfill True
        yfill True

    hbox:
        spacing 26
        xalign 0.5
        yalign 0.5

        # ── left panel: track list ──
        frame:
            at mr_panel_fade
            background "#D8FFF4F2"
            xsize 420
            ysize 820
            padding (24, 24)

            vbox:
                spacing 14
                text "Music Room" size 36 color "#08A9C0" bold True
                text "Practice unlocked charts and preview character themes." size 18 color "#064A67"

                null height 8

                viewport:
                    draggable True
                    mousewheel True
                    ymaximum 660

                    vbox:
                        spacing 8
                        for song_id in ordered_song_ids():
                            $ row_song = RHYTHM_SONGS[song_id]
                            $ is_selected = song_id == music_room_selected
                            button:
                                xfill True
                                if is_selected:
                                    background "#0AA9C055"
                                else:
                                    background "#FFFFFF80"
                                hover_background "#9EFFF0B8"
                                padding (14, 10)
                                action [
                                    SetVariable("music_room_selected", song_id),
                                    Function(preview_music_song, song_id)
                                ]

                                hbox:
                                    spacing 10
                                    yalign 0.5
                                    text "[row_song['title']]" size 22 color "#064A67"
                                    text "[best_grade(song_id)]" size 20 color "#007D98" bold True

                        null height 6
                        for song_id in locked_song_ids():
                            $ row_song = RHYTHM_SONGS[song_id]
                            button:
                                xfill True
                                background "#FFFFFF66"
                                padding (14, 10)
                                action SetVariable("music_room_selected", song_id)

                                hbox:
                                    spacing 10
                                    yalign 0.5
                                    text "[row_song['title']]" size 22 color "#397A8B"
                                    text "LOCKED" size 18 color "#397A8B"

        # ── right panel: track details ──
        frame:
            at mr_panel_fade
            background "#F3FFFCF2"
            xsize 980
            ysize 820
            padding (28, 28)

            vbox:
                spacing 18

                # Preserve the background aspect ratio in the header preview.
                frame:
                    background "#C8F5F4"
                    xsize 924
                    ysize 240
                    xalign 0.5
                    padding (0, 0)

                    add Transform(song["background"], fit="contain", xysize=(924, 240), xalign=0.5, yalign=0.5)

                hbox:
                    spacing 20

                    # song info
                    vbox:
                        spacing 8
                        xsize 580
                        text "[song['title']]" size 40 bold True color "#064A67"
                        text "[song['character']]  |  [song['artist']]" size 22 color "#397A8B"

                        hbox:
                            spacing 16
                            text "Difficulty [song['difficulty']]" size 22 color "#397A8B"
                            text "Grade [result.get('grade', '-')]" size 22 color "#007D98" bold True

                        null height 4
                        text "[song['description']]" size 20 color "#064A67"
                        text "[unlock_text(song['id'])]" size 18 color "#397A8B"

                    # preview stats
                    frame:
                        background "#D8FFF4EE"
                        xsize 300
                        ysize 200
                        padding (18, 16)

                        vbox:
                            spacing 8
                            text "Preview" size 26 bold True color "#08A9C0"
                            text "[music_position_text()] / [format_time(song['length'])]" at mr_timer_pulse size 22 color "#064A67"
                            text "Best score [result.get('score', 0)]" size 20 color "#064A67"
                            text "Best combo [result.get('max_combo', 0)]" size 20 color "#007D98"
                            text "Accuracy [result.get('accuracy_text', '--')]" size 20 color "#064A67"

                # controls bar
                frame:
                    background "#D8FFF4EE"
                    xfill True
                    padding (20, 18)

                    vbox:
                        spacing 12
                        text "Volume" size 22 color "#064A67"
                        bar value Preference("music_room_mixer volume") xmaximum 600

                        hbox:
                            spacing 14

                            textbutton "Preview":
                                sensitive unlocked
                                text_size 22
                                text_color "#064A67"
                                text_hover_color "#007D98"
                                action Function(preview_music_song, music_room_selected)

                            textbutton "Stop":
                                text_size 22
                                text_color "#064A67"
                                text_hover_color "#007D98"
                                action Function(stop_preview_music)

                            if in_game:
                                textbutton "Select Chart":
                                    sensitive unlocked
                                    text_size 22
                                    text_color "#064A67"
                                    text_hover_color "#007D98"
                                    action Return(music_room_selected)

                            textbutton "Back":
                                text_size 22
                                text_color "#064A67"
                                text_hover_color "#007D98"
                                action Return("__back__" if in_game else None)
