**Project Updates**

*24th November 2026 (Taksh)* 
- Created a GitHub Repository.
- Created a file for project updates.
- Created a readme file for project description.
- Added project description to the readme file.
- Created main.py


*2 December 2026 (Sufi)*
- Created the main application window using PyQt6.
- Designed the Casino Royale main menu.
- Added a dark green background and a gold game title.
- Created four menu buttons: Play Game, How to Play, Settings and Exit.
- Added custom button styling.
- Created an AnimatedButton class.
- Added smooth button hover animations and a gold glowing effect.

*4 December 2026 (Sufi)*
- Improved the main menu design.
- Added a dark green gradient background.
- Added playing card symbols to the title and menu buttons.
- Added a double gold border to the buttons.
- Added a moving golden shine effect when hovering over the buttons.
- Changed the mouse cursor to a pointing hand when hovering.
- Improved the spacing and alignment of the main menu.
- Added a Blackjack subtitle.
- Created an assets folder for the game images.
- Added a custom background image with playing cards and casino chips.
- Completed the main menu design


*9 December 2026 (Sufi)*
- Improved the main menu design and animations.
- Replaced the Settings and Exit buttons with smaller icons.
- Added a sound on/off icon.
- Added background music and volume controls.
- Added moving gold particles to the background.
- Added a pulsing gold glow effect to the game title.
- Added a rotating animation to the Settings icon.
- Added a smooth fade-in animation when opening the game.
- Created Settings and How to Play pop-up windows.
- Created a new gameplay screen in gameplay.py.
- Designed a luxury casino table with a dark green and gold theme.
- Added casino chips and a deck of playing cards.
- Created dealer and player card areas.
- Added dealer and player score displays.
- Created Hit, Stand and New Round buttons.
- Added smooth card dealing animations.
- Added hover animations and golden shine effects to the gameplay buttons.
- Added winning confetti and losing glow effects.
- Connected the main menu to the gameplay screen.
- Added navigation back to the main menu.
- Synchronised sound controls between both screens.
- Added signals for backend integration.
- Added temporary background music to test the audio functionality.
- Completed the initial GUI design for both screens.
- Backend integration and full gameplay testing are still pending.

*December 13, 2026 (Taksh)*

-mechanics separately from the graphical interface.

-Implemented a standard 52-card deck with automatic shuffling.

-Added card dealing logic for both the player and dealer.

-Implemented accurate card values

-Number cards retain their face value.

-Jack, Queen and King are worth 10.

-Ace is worth either 1 or 11, depending on the hand total.

-Added automatic Blackjack detection.

-Implemented the Hit functionality, allowing the player to draw another card.

-Implemented the Stand functionality, ending the player's turn and starting the dealer's turn.

-Added automatic bust detection when the player's hand exceeds 21.

-Automatically ends the player's turn when they reach 21.

-Integrated BlackjackGame from blackjack_logic.py into the existing GameplayWindow in gameplay.py.

-Replaced the previous demonstration cards with actual randomly generated cards.

-Connected the Hit and Stand buttons to the game engine.

-Connected the New Round button to start a fresh game.

-Added automatic score updates after dealing cards.

-Implemented the dealer's hidden card reveal after the player's turn.

-Preserved the existing card-dealing animations and interface design.