# TODO: Translation updated at 2025-08-16 21:10

translate estonian strings:

    # gui/game/screens.rpy:9
    old "## Styles"
    new ""

    # gui/game/screens.rpy:81
    old "## In-game screens"
    new ""

    # gui/game/screens.rpy:85
    old "## Say screen"
    new ""

    # gui/game/screens.rpy:87
    old "## The say screen is used to display dialogue to the player. It takes two parameters, who and what, which are the name of the speaking character and the text to be displayed, respectively. (The who parameter can be None if no name is given.)"
    new ""

    # gui/game/screens.rpy:92
    old "## This screen must create a text displayable with id \"what\", as Ren'Py uses this to manage text display. It can also create displayables with id \"who\" and id \"window\" to apply style properties."
    new ""

    # gui/game/screens.rpy:96
    old "## https://www.renpy.org/doc/html/screen_special.html#say"
    new ""

    # gui/game/screens.rpy:113
    old "## If there's a side image, display it above the text. Do not display on the phone variant - there's no room."
    new ""

    # gui/game/screens.rpy:119
    old "## Make the namebox available for styling through the Character object."
    new ""

    # gui/game/screens.rpy:164
    old "## Input screen"
    new ""

    # gui/game/screens.rpy:166
    old "## This screen is used to display renpy.input. The prompt parameter is used to pass a text prompt in."
    new ""

    # gui/game/screens.rpy:169
    old "## This screen must create an input displayable with id \"input\" to accept the various input parameters."
    new ""

    # gui/game/screens.rpy:172
    old "## https://www.renpy.org/doc/html/screen_special.html#input"
    new ""

    # gui/game/screens.rpy:199
    old "## Choice screen"
    new ""

    # gui/game/screens.rpy:201
    old "## This screen is used to display the in-game choices presented by the menu statement. The one parameter, items, is a list of objects, each with caption and action fields."
    new ""

    # gui/game/screens.rpy:205
    old "## https://www.renpy.org/doc/html/screen_special.html#choice"
    new ""

    # gui/game/screens.rpy:233
    old "## Quick Menu screen"
    new ""

    # gui/game/screens.rpy:235
    old "## The quick menu is displayed in-game to provide easy access to the out-of-game menus."
    new ""

    # gui/game/screens.rpy:240
    old "## Ensure this appears on top of other screens."
    new ""

    # gui/game/screens.rpy:249
    old "Back"
    new ""

    # gui/game/screens.rpy:250
    old "History"
    new ""

    # gui/game/screens.rpy:251
    old "Skip"
    new ""

    # gui/game/screens.rpy:252
    old "Auto"
    new ""

    # gui/game/screens.rpy:253
    old "Save"
    new ""

    # gui/game/screens.rpy:254
    old "Q.Save"
    new ""

    # gui/game/screens.rpy:255
    old "Q.Load"
    new ""

    # gui/game/screens.rpy:256
    old "Prefs"
    new ""

    # gui/game/screens.rpy:259
    old "## This code ensures that the quick_menu screen is displayed in-game, whenever the player has not explicitly hidden the interface."
    new ""

    # gui/game/screens.rpy:282
    old "## Main and Game Menu Screens"
    new ""

    # gui/game/screens.rpy:285
    old "## Navigation screen"
    new ""

    # gui/game/screens.rpy:287
    old "## This screen is included in the main and game menus, and provides navigation to other menus, and to start the game."
    new ""

    # gui/game/screens.rpy:302
    old "Start"
    new ""

    # gui/game/screens.rpy:310
    old "Load"
    new ""

    # gui/game/screens.rpy:312
    old "Preferences"
    new ""

    # gui/game/screens.rpy:316
    old "End Replay"
    new ""

    # gui/game/screens.rpy:320
    old "Main Menu"
    new ""

    # gui/game/screens.rpy:322
    old "About"
    new ""

    # gui/game/screens.rpy:326
    old "## Help isn't necessary or relevant to mobile devices."
    new ""

    # gui/game/screens.rpy:327
    old "Help"
    new ""

    # gui/game/screens.rpy:331
    old "## The quit button is banned on iOS and unnecessary on Android and Web."
    new ""

    # gui/game/screens.rpy:332
    old "Quit"
    new ""

    # gui/game/screens.rpy:346
    old "## Main Menu screen"
    new ""

    # gui/game/screens.rpy:348
    old "## Used to display the main menu when Ren'Py starts."
    new ""

    # gui/game/screens.rpy:350
    old "## https://www.renpy.org/doc/html/screen_special.html#main-menu"
    new ""

    # gui/game/screens.rpy:354
    old "## This ensures that any other menu screen is replaced."
    new ""

    # gui/game/screens.rpy:359
    old "## This empty frame darkens the main menu."
    new ""

    # gui/game/screens.rpy:363
    old "## The use statement includes another screen inside this one. The actual contents of the main menu are in the navigation screen."
    new ""

    # gui/game/screens.rpy:408
    old "## Game Menu screen"
    new ""

    # gui/game/screens.rpy:410
    old "## This lays out the basic common structure of a game menu screen. It's called with the screen title, and displays the background, title, and navigation."
    new ""

    # gui/game/screens.rpy:413
    old "## The scroll parameter can be None, or one of \"viewport\" or \"vpgrid\". This screen is intended to be used with one or more children, which are transcluded (placed) inside it."
    new ""

    # gui/game/screens.rpy:431
    old "## Reserve space for the navigation section."
    new ""

    # gui/game/screens.rpy:477
    old "Return"
    new ""

    # gui/game/screens.rpy:540
    old "## About screen"
    new ""

    # gui/game/screens.rpy:542
    old "## This screen gives credit and copyright information about the game and Ren'Py."
    new ""

    # gui/game/screens.rpy:545
    old "## There's nothing special about this screen, and hence it also serves as an example of how to make a custom screen."
    new ""

    # gui/game/screens.rpy:552
    old "## This use statement includes the game_menu screen inside this one. The vbox child is then included inside the viewport inside the game_menu screen."
    new ""

    # gui/game/screens.rpy:562
    old "Version [config.version!t]\n"
    new ""

    # gui/game/screens.rpy:564
    old "## gui.about is usually set in options.rpy."
    new ""

    # gui/game/screens.rpy:568
    old "Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]"
    new ""

    # gui/game/screens.rpy:579
    old "## Load and Save screens"
    new ""

    # gui/game/screens.rpy:581
    old "## These screens are responsible for letting the player save the game and load it again. Since they share nearly everything in common, both are implemented in terms of a third screen, file_slots."
    new ""

    # gui/game/screens.rpy:585
    old "## https://www.renpy.org/doc/html/screen_special.html#save https://www.renpy.org/doc/html/screen_special.html#load"
    new ""

    # gui/game/screens.rpy:604
    old "Page {}"
    new ""

    # gui/game/screens.rpy:604
    old "Automatic saves"
    new ""

    # gui/game/screens.rpy:604
    old "Quick saves"
    new ""

    # gui/game/screens.rpy:610
    old "## This ensures the input will get the enter event before any of the buttons do."
    new ""

    # gui/game/screens.rpy:614
    old "## The page name, which can be edited by clicking on a button."
    new ""

    # gui/game/screens.rpy:626
    old "## The grid of file slots."
    new ""

    # gui/game/screens.rpy:646
    old "{#file_time}%A, %B %d %Y, %H:%M"
    new ""

    # gui/game/screens.rpy:646
    old "empty slot"
    new ""

    # gui/game/screens.rpy:654
    old "## Buttons to access other pages."
    new ""

    # gui/game/screens.rpy:666
    old "<"
    new ""

    # gui/game/screens.rpy:670
    old "{#auto_page}A"
    new ""

    # gui/game/screens.rpy:673
    old "{#quick_page}Q"
    new ""

    # gui/game/screens.rpy:675
    old "## range(1, 10) gives the numbers from 1 to 9."
    new ""

    # gui/game/screens.rpy:679
    old ">"
    new ""

    # gui/game/screens.rpy:684
    old "Upload Sync"
    new ""

    # gui/game/screens.rpy:688
    old "Download Sync"
    new ""

    # gui/game/screens.rpy:726
    old "## Preferences screen"
    new ""

    # gui/game/screens.rpy:728
    old "## The preferences screen allows the player to configure the game to better suit themselves."
    new ""

    # gui/game/screens.rpy:731
    old "## https://www.renpy.org/doc/html/screen_special.html#preferences"
    new ""

    # gui/game/screens.rpy:748
    old "Display"
    new ""

    # gui/game/screens.rpy:749
    old "Window"
    new ""

    # gui/game/screens.rpy:750
    old "Fullscreen"
    new ""

    # gui/game/screens.rpy:755
    old "Unseen Text"
    new ""

    # gui/game/screens.rpy:756
    old "After Choices"
    new ""

    # gui/game/screens.rpy:757
    old "Transitions"
    new ""

    # gui/game/screens.rpy:759
    old "## Additional vboxes of type \"radio_pref\" or \"check_pref\" can be added here, to add additional creator-defined preferences."
    new ""

    # gui/game/screens.rpy:770
    old "Text Speed"
    new ""

    # gui/game/screens.rpy:774
    old "Auto-Forward Time"
    new ""

    # gui/game/screens.rpy:781
    old "Music Volume"
    new ""

    # gui/game/screens.rpy:788
    old "Sound Volume"
    new ""

    # gui/game/screens.rpy:794
    old "Test"
    new ""

    # gui/game/screens.rpy:798
    old "Voice Volume"
    new ""

    # gui/game/screens.rpy:809
    old "Mute All"
    new ""

    # gui/game/screens.rpy:885
    old "## History screen"
    new ""

    # gui/game/screens.rpy:887
    old "## This is a screen that displays the dialogue history to the player. While there isn't anything special about this screen, it does have to access the dialogue history stored in _history_list."
    new ""

    # gui/game/screens.rpy:891
    old "## https://www.renpy.org/doc/html/history.html"
    new ""

    # gui/game/screens.rpy:897
    old "## Avoid predicting this screen, as it can be very large."
    new ""

    # gui/game/screens.rpy:908
    old "## This lays things out properly if history_height is None."
    new ""

    # gui/game/screens.rpy:918
    old "## Take the color of the who text from the Character, if set."
    new ""

    # gui/game/screens.rpy:927
    old "The dialogue history is empty."
    new ""

    # gui/game/screens.rpy:930
    old "## This determines what tags are allowed to be displayed on the history screen."
    new ""

    # gui/game/screens.rpy:975
    old "## Help screen"
    new ""

    # gui/game/screens.rpy:977
    old "## A screen that gives information about key and mouse bindings. It uses other screens (keyboard_help, mouse_help, and gamepad_help) to display the actual help."
    new ""

    # gui/game/screens.rpy:996
    old "Keyboard"
    new ""

    # gui/game/screens.rpy:997
    old "Mouse"
    new ""

    # gui/game/screens.rpy:1000
    old "Gamepad"
    new ""

    # gui/game/screens.rpy:1013
    old "Enter"
    new ""

    # gui/game/screens.rpy:1014
    old "Advances dialogue and activates the interface."
    new ""

    # gui/game/screens.rpy:1017
    old "Space"
    new ""

    # gui/game/screens.rpy:1018
    old "Advances dialogue without selecting choices."
    new ""

    # gui/game/screens.rpy:1021
    old "Arrow Keys"
    new ""

    # gui/game/screens.rpy:1022
    old "Navigate the interface."
    new ""

    # gui/game/screens.rpy:1025
    old "Escape"
    new ""

    # gui/game/screens.rpy:1026
    old "Accesses the game menu."
    new ""

    # gui/game/screens.rpy:1029
    old "Ctrl"
    new ""

    # gui/game/screens.rpy:1030
    old "Skips dialogue while held down."
    new ""

    # gui/game/screens.rpy:1033
    old "Tab"
    new ""

    # gui/game/screens.rpy:1034
    old "Toggles dialogue skipping."
    new ""

    # gui/game/screens.rpy:1037
    old "Page Up"
    new ""

    # gui/game/screens.rpy:1038
    old "Rolls back to earlier dialogue."
    new ""

    # gui/game/screens.rpy:1041
    old "Page Down"
    new ""

    # gui/game/screens.rpy:1042
    old "Rolls forward to later dialogue."
    new ""

    # gui/game/screens.rpy:1046
    old "Hides the user interface."
    new ""

    # gui/game/screens.rpy:1050
    old "Takes a screenshot."
    new ""

    # gui/game/screens.rpy:1054
    old "Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}."
    new ""

    # gui/game/screens.rpy:1058
    old "Opens the accessibility menu."
    new ""

    # gui/game/screens.rpy:1064
    old "Left Click"
    new ""

    # gui/game/screens.rpy:1068
    old "Middle Click"
    new ""

    # gui/game/screens.rpy:1072
    old "Right Click"
    new ""

    # gui/game/screens.rpy:1076
    old "Mouse Wheel Up"
    new ""

    # gui/game/screens.rpy:1080
    old "Mouse Wheel Down"
    new ""

    # gui/game/screens.rpy:1087
    old "Right Trigger\nA/Bottom Button"
    new ""

    # gui/game/screens.rpy:1091
    old "Left Trigger\nLeft Shoulder"
    new ""

    # gui/game/screens.rpy:1095
    old "Right Shoulder"
    new ""

    # gui/game/screens.rpy:1099
    old "D-Pad, Sticks"
    new ""

    # gui/game/screens.rpy:1103
    old "Start, Guide, B/Right Button"
    new ""

    # gui/game/screens.rpy:1107
    old "Y/Top Button"
    new ""

    # gui/game/screens.rpy:1110
    old "Calibrate"
    new ""

    # gui/game/screens.rpy:1138
    old "## Additional screens"
    new ""

    # gui/game/screens.rpy:1142
    old "## Confirm screen"
    new ""

    # gui/game/screens.rpy:1144
    old "## The confirm screen is called when Ren'Py wants to ask the player a yes or no question."
    new ""

    # gui/game/screens.rpy:1147
    old "## https://www.renpy.org/doc/html/screen_special.html#confirm"
    new ""

    # gui/game/screens.rpy:1151
    old "## Ensure other screens do not get input while this screen is displayed."
    new ""

    # gui/game/screens.rpy:1175
    old "Yes"
    new ""

    # gui/game/screens.rpy:1176
    old "No"
    new ""

    # gui/game/screens.rpy:1178
    old "## Right-click and escape answer \"no\"."
    new ""

    # gui/game/screens.rpy:1205
    old "## Skip indicator screen"
    new ""

    # gui/game/screens.rpy:1207
    old "## The skip_indicator screen is displayed to indicate that skipping is in progress."
    new ""

    # gui/game/screens.rpy:1210
    old "## https://www.renpy.org/doc/html/screen_special.html#skip-indicator"
    new ""

    # gui/game/screens.rpy:1222
    old "Skipping"
    new ""

    # gui/game/screens.rpy:1229
    old "## This transform is used to blink the arrows one after another."
    new ""

    # gui/game/screens.rpy:1256
    old "## We have to use a font that has the BLACK RIGHT-POINTING SMALL TRIANGLE glyph in it."
    new ""

    # gui/game/screens.rpy:1261
    old "## Notify screen"
    new ""

    # gui/game/screens.rpy:1263
    old "## The notify screen is used to show the player a message. (For example, when the game is quicksaved or a screenshot has been taken.)"
    new ""

    # gui/game/screens.rpy:1266
    old "## https://www.renpy.org/doc/html/screen_special.html#notify-screen"
    new ""

    # gui/game/screens.rpy:1300
    old "## NVL screen"
    new ""

    # gui/game/screens.rpy:1302
    old "## This screen is used for NVL-mode dialogue and menus."
    new ""

    # gui/game/screens.rpy:1304
    old "## https://www.renpy.org/doc/html/screen_special.html#nvl"
    new ""

    # gui/game/screens.rpy:1315
    old "## Displays dialogue in either a vpgrid or the vbox."
    new ""

    # gui/game/screens.rpy:1328
    old "## Displays the menu, if given. The menu may be displayed incorrectly if config.narrator_menu is set to True."
    new ""

    # gui/game/screens.rpy:1358
    old "## This controls the maximum number of NVL-mode entries that can be displayed at once."
    new ""

    # gui/game/screens.rpy:1418
    old "## Bubble screen"
    new ""

    # gui/game/screens.rpy:1420
    old "## The bubble screen is used to display dialogue to the player when using speech bubbles. The bubble screen takes the same parameters as the say screen, must create a displayable with the id of \"what\", and can create displayables with the \"namebox\", \"who\", and \"window\" ids."
    new ""

    # gui/game/screens.rpy:1425
    old "## https://www.renpy.org/doc/html/bubble.html#bubble-screen"
    new ""

    # gui/game/screens.rpy:1513
    old "## Mobile Variants"
    new ""

    # gui/game/screens.rpy:1520
    old "## Since a mouse may not be present, we replace the quick menu with a version that uses fewer and bigger buttons that are easier to touch."
    new ""

    # gui/game/screens.rpy:1536
    old "Menu"
    new ""

