
# Import libraries
import sys
import os
import random
import math

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel,
    QPushButton, QVBoxLayout, QHBoxLayout, QDialog,
    QSlider, QGraphicsDropShadowEffect,
    QGraphicsOpacityEffect, QMessageBox
)

from PyQt6.QtCore import (
    Qt, QSize, QVariantAnimation, QEasingCurve,
    QTimer, QUrl, QByteArray, QPropertyAnimation
)

from PyQt6.QtGui import (
    QPainter, QColor, QPen, QLinearGradient,
    QBrush, QPixmap, QIcon
)

from PyQt6.QtSvg import QSvgRenderer

from PyQt6.QtMultimedia import (
    QMediaPlayer, QAudioOutput, QSoundEffect
)

from gameplay import GameplayWindow


# Get the assets folder
ASSETS = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "assets"
)

# Set the main gold colour
GOLD = "#E5C76B"


# Create the main button style
BUTTON_STYLE = """
    QPushButton {
        background: qlineargradient(
            x1:0, y1:0, x2:0, y2:1,
            stop:0 #302611,
            stop:1 #080b08
        );

        color: #FFE6A0;
        font: bold 20px Georgia;
        border: 2px solid #D4AF37;
        border-radius: 6px;
    }

    QPushButton:pressed {
        background: #A98228;
        color: black;
    }
"""


# Create moving gold particles
class Particles(QWidget):

    def __init__(self, parent):
        super().__init__(parent)

        # Allow the mouse to pass through the particles
        self.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents
        )

        # Create 32 random particles
        self.points = [
            [
                random.random(),
                random.random(),
                random.uniform(1, 2.5),
                random.uniform(0.0003, 0.0012)
            ]
            for _ in range(32)
        ]

        # Create a timer for the animation
        self.timer = QTimer(self)

        self.timer.timeout.connect(
            self.move_particles
        )

        self.timer.start(33)

    # Move the particles upwards
    def move_particles(self):

        for p in self.points:
            p[1] = (p[1] - p[3]) % 1

        self.update()

    # Draw the gold particles
    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        painter.setPen(Qt.PenStyle.NoPen)

        for x, y, r, speed in self.points:

            # Draw the outer glow
            painter.setBrush(
                QColor(255, 215, 100, 35)
            )

            painter.drawEllipse(
                int(x * self.width() - r * 2),
                int(y * self.height() - r * 2),
                int(r * 4),
                int(r * 4)
            )

            # Draw the particle
            painter.setBrush(
                QColor(255, 230, 150, 150)
            )

            painter.drawEllipse(
                int(x * self.width() - r),
                int(y * self.height() - r),
                int(r * 2),
                int(r * 2)
            )


# Create animated menu buttons
class AnimatedButton(QPushButton):

    def __init__(self, text, primary=False):
        super().__init__(text)

        # Set the normal button size
        self.setFixedSize(250, 50)

        # Apply the button style
        self.setStyleSheet(BUTTON_STYLE)

        # Change the mouse cursor
        self.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        # Create the size animation
        self.animation = QVariantAnimation(self)

        self.animation.setDuration(350)

        self.animation.setEasingCurve(
            QEasingCurve.Type.OutCubic
        )

        self.animation.valueChanged.connect(
            self.setFixedSize
        )

        # Set the starting position of the shine
        self.shine = -1.0

        # Create the shine animation
        self.shine_animation = QVariantAnimation(self)

        self.shine_animation.setDuration(700)

        self.shine_animation.setStartValue(-1.0)

        self.shine_animation.setEndValue(2.0)

        self.shine_animation.valueChanged.connect(
            self.update_shine
        )

        # Create the golden glow
        self.glow = QGraphicsDropShadowEffect(self)

        self.glow.setOffset(0, 0)

        self.glow.setColor(
            QColor(229, 199, 107, 160)
        )

        self.glow.setBlurRadius(7)

        self.setGraphicsEffect(self.glow)

        # Add a pulsing glow to the Play Game button
        if primary:

            self.pulse = QVariantAnimation(self)

            self.pulse.setDuration(3000)

            self.pulse.setStartValue(7.0)

            self.pulse.setKeyValueAt(0.5, 25.0)

            self.pulse.setEndValue(7.0)

            self.pulse.setLoopCount(-1)

            self.pulse.valueChanged.connect(
                self.glow.setBlurRadius
            )

            self.pulse.start()

    # Change the button size
    def animate_size(self, size):

        self.animation.stop()

        self.animation.setStartValue(self.size())

        self.animation.setEndValue(size)

        self.animation.start()

    # Make the button bigger when hovering
    def enterEvent(self, event):

        self.animate_size(QSize(280, 56))

        self.shine_animation.stop()

        self.shine_animation.start()

        super().enterEvent(event)

    # Return the button to its normal size
    def leaveEvent(self, event):

        self.animate_size(QSize(250, 50))

        self.shine_animation.stop()

        self.update_shine(-1.0)

        super().leaveEvent(event)

    # Update the shine position
    def update_shine(self, value):

        self.shine = value

        self.update()

    # Draw the inner border and shine
    def paintEvent(self, event):

        super().paintEvent(event)

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        # Draw the inner gold border
        painter.setPen(
            QPen(QColor(GOLD), 1)
        )

        painter.drawRoundedRect(
            self.rect().adjusted(5, 5, -6, -6),
            3, 3
        )

        # Calculate the shine position
        x = self.shine * self.width()

        gradient = QLinearGradient(
            x - 50, 0, x + 50, 0
        )

        gradient.setColorAt(
            0, QColor(255, 215, 0, 0)
        )

        gradient.setColorAt(
            0.5, QColor(255, 230, 150, 100)
        )

        gradient.setColorAt(
            1, QColor(255, 215, 0, 0)
        )

        # Draw the moving shine
        painter.fillRect(
            self.rect().adjusted(6, 6, -6, -6),
            QBrush(gradient)
        )


# Create small icon buttons
class IconButton(QPushButton):

    def __init__(self, kind, tooltip):
        super().__init__()

        self.kind = kind

        self.angle = 0.0

        self.hovered = False

        # Set the small button size
        self.setFixedSize(38, 38)

        self.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.setToolTip(tooltip)

        self.setAccessibleName(tooltip)

        # Remove the background and border
        self.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
            }
        """)

        # Create the rotation animation
        self.rotation = QVariantAnimation(self)

        self.rotation.setDuration(400)

        self.rotation.valueChanged.connect(
            self.rotate_icon
        )

        self.toggled.connect(
            lambda _: self.update()
        )

    # Rotate the settings icon
    def rotate_icon(self, value):

        self.angle = value

        self.update()

    # Add hover effects
    def enterEvent(self, event):

        self.hovered = True

        # Rotate the settings icon
        if self.kind == "settings":

            self.rotation.stop()

            self.rotation.setStartValue(
                self.angle
            )

            self.rotation.setEndValue(
                self.angle + 90
            )

            self.rotation.start()

        self.update()

        super().enterEvent(event)

    # Reset the hover effect
    def leaveEvent(self, event):

        self.hovered = False

        self.update()

        super().leaveEvent(event)

    # Draw the icons
    def paintEvent(self, event):

        super().paintEvent(event)

        # Change the exit icon to red
        if self.hovered and self.kind == "exit":

            color = "#FF5555"

        elif self.hovered:

            color = "#FFF1B0"

        else:

            color = GOLD

        # Create the settings icon
        if self.kind == "settings":

            shape = """
                <path d="M10 2h4l1 3 3 1 3-1
                2 4-2 2v3l2 2-2 4-3-1-3 1-1 3
                h-4l-1-3-3-1-3 1-2-4 2-2v-3
                L1 9l2-4 3 1 3-1z"/>

                <circle cx="12" cy="12" r="3.5"/>
            """

        # Create the exit icon
        elif self.kind == "exit":

            shape = """
                <path d="M12 2v10
                M6 5a9 9 0 1 0 12 0"/>
            """

        # Create the speaker icon
        else:

            if self.isChecked():

                waves = "M16 9l6 6 M22 9l-6 6"

            else:

                waves = (
                    "M15 9q4 3 0 6 "
                    "M18 5q8 7 0 14"
                )

            shape = f"""
                <path d="M3 9h4l5-4v14l-5-4H3z M0 0"/>
                <path d="{waves}"/>
            """

        # Create the SVG image
        svg = f"""
            <svg xmlns="http://www.w3.org/2000/svg"
                 viewBox="0 0 24 24"
                 fill="none"
                 stroke="{color}"
                 stroke-width="1.6"
                 stroke-linecap="round"
                 stroke-linejoin="round">

                {shape}

            </svg>
        """

        renderer = QSvgRenderer(
            QByteArray(svg.encode())
        )

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        # Set the centre of the icon
        painter.translate(19, 19)

        painter.rotate(self.angle)

        # Make the icon slightly bigger when hovering
        size = 27 if self.hovered else 23

        painter.translate(
            -size / 2,
            -size / 2
        )

        painter.scale(
            size / 24,
            size / 24
        )

        from PyQt6.QtCore import QRectF

        renderer.render(
            painter,
            QRectF(0, 0, 24, 24)
        )


# Create the main window
class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        # Set the window title
        self.setWindowTitle(
            "Casino Royale - Blackjack"
        )

        # Set the window size
        self.resize(1000, 650)

        self.setMinimumSize(650, 480)

        # Create the main widget
        self.central_widget = QWidget()

        self.central_widget.setObjectName(
            "main_menu"
        )

        # Get the background image
        background = os.path.join(
            ASSETS,
            "background_image.png"
        ).replace("\\", "/")

        # Apply the background image
        self.central_widget.setStyleSheet(f"""
            QWidget#main_menu {{
                background-color: #003524;
                border-image: url("{background}")
                0 0 0 0 stretch stretch;
            }}
        """)

        self.setCentralWidget(
            self.central_widget
        )

        # Add floating gold particles
        self.particles = Particles(
            self.central_widget
        )

        self.particles.lower()

        self.particles.setGeometry(
            self.central_widget.rect()
        )

        # Create the audio output
        self.audio_output = QAudioOutput(self)

        # Set the default volume to 30%
        self.audio_output.setVolume(0.3)

        # Create the music player
        self.music_player = QMediaPlayer(self)

        self.music_player.setAudioOutput(
            self.audio_output
        )

        # Get the background music file
        music_path = os.path.join(
            ASSETS,
            "sounds",
            "background_music.mp3"
        )

        # Play music if the file exists
        if os.path.isfile(music_path):

            self.music_player.setSource(
                QUrl.fromLocalFile(music_path)
            )

            self.music_player.setLoops(
                QMediaPlayer.Loops.Infinite
            )

            self.music_player.play()

        # Create optional sound effects
        self.effects = {}

        for name in ("hover", "click"):

            path = os.path.join(
                ASSETS,
                "sounds",
                name + ".wav"
            )

            if os.path.isfile(path):

                effect = QSoundEffect(self)

                effect.setSource(
                    QUrl.fromLocalFile(path)
                )

                effect.setVolume(0.25)

                self.effects[name] = effect

        # Create the main vertical layout
        self.layout = QVBoxLayout(
            self.central_widget
        )

        self.layout.setContentsMargins(
            40, 40, 40, 40
        )

        self.layout.setSpacing(20)

        self.layout.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # Create the card symbols
        self.card_symbols = self.make_label(
            "♠  ♥  ♣  ♦",
            30
        )

        # Create the main title
        self.title = self.make_label(
            "CASINO ROYALE",
            48
        )

        # Apply the metallic gold effect
        self.title.setStyleSheet("""
            background: transparent;

            color: qlineargradient(
                x1:0, y1:0, x2:0, y2:1,
                stop:0 #FFF5CE,
                stop:0.45 #F5D16B,
                stop:1 #B7892C
            );

            font: bold 48px Georgia;
        """)

        # Create the subtitle
        self.subtitle = self.make_label(
            "───  B L A C K J A C K  ───",
            16
        )

        # Add the labels to the layout
        for label in (
            self.card_symbols,
            self.title,
            self.subtitle
        ):

            self.layout.addWidget(label)

        # Create the title glow
        self.title_glow = QGraphicsDropShadowEffect(
            self.title
        )

        self.title_glow.setOffset(0, 0)

        self.title_glow.setColor(
            QColor(255, 215, 80, 170)
        )

        self.title.setGraphicsEffect(
            self.title_glow
        )

        # Create the breathing glow animation
        self.title_animation = QVariantAnimation(self)

        self.title_animation.setDuration(3500)

        self.title_animation.setStartValue(5.0)

        self.title_animation.setKeyValueAt(
            0.5, 28.0
        )

        self.title_animation.setEndValue(5.0)

        self.title_animation.setLoopCount(-1)

        self.title_animation.valueChanged.connect(
            self.title_glow.setBlurRadius
        )

        self.title_animation.start()

        # Add space before the buttons
        self.layout.addSpacing(15)

        # Create the Play Game button
        self.play_button = AnimatedButton(
            "♠   PLAY GAME",
            True
        )

        # Create the How to Play button
        self.help_button = AnimatedButton(
            "♥   HOW TO PLAY"
        )

        # Add the main buttons
        for button in (
            self.play_button,
            self.help_button
        ):

            self.layout.addWidget(
                button,
                alignment=Qt.AlignmentFlag.AlignCenter
            )

        # Create the horizontal icon layout
        self.icon_layout = QHBoxLayout()

        self.icon_layout.setSpacing(18)

        self.icon_layout.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        # Create the settings icon
        self.settings_button = IconButton(
            "settings",
            "Settings"
        )

        # Create the exit icon
        self.exit_button = IconButton(
            "exit",
            "Exit Game"
        )

        # Create the speaker icon
        self.sound_button = IconButton(
            "sound",
            "Mute Sound"
        )

        # Allow the speaker to switch on and off
        self.sound_button.setCheckable(True)

        # Add the small icons
        for button in (
            self.settings_button,
            self.exit_button,
            self.sound_button
        ):

            self.icon_layout.addWidget(button)

        self.layout.addLayout(
            self.icon_layout
        )

        # Connect the speaker button
        self.sound_button.toggled.connect(
            self.toggle_sound
        )

        # Connect the settings button
        self.settings_button.clicked.connect(
            self.open_settings
        )

        # Connect the exit button
        self.exit_button.clicked.connect(
            self.close
        )

        # Connect the How to Play button
        self.help_button.clicked.connect(
            self.open_help
        )

        # Connect the Play Game button
        self.play_button.clicked.connect(
            self.open_game
        )

        # Connect the sound effects
        for button in (
            self.play_button,
            self.help_button,
            self.settings_button,
            self.exit_button,
            self.sound_button
        ):

            button.clicked.connect(
                lambda checked=False:
                self.play_effect("click")
            )

            button.installEventFilter(self)

        # Create the entrance animation
        self.setWindowOpacity(0.0)

        self.entrance = QPropertyAnimation(
            self,
            b"windowOpacity",
            self
        )

        self.entrance.setDuration(1100)

        self.entrance.setStartValue(0.0)

        self.entrance.setEndValue(1.0)

        QTimer.singleShot(
            0,
            self.entrance.start
        )

    # Create a gold label
    def make_label(self, text, size):

        label = QLabel(text)

        label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        label.setStyleSheet(f"""
            background: transparent;
            color: {GOLD};
            font: {size}px Georgia;
        """)

        return label

    # Resize the particles with the window
    def resizeEvent(self, event):

        super().resizeEvent(event)

        if hasattr(self, "particles"):

            self.particles.setGeometry(
                self.central_widget.rect()
            )

    # Play a sound when hovering
    def eventFilter(self, obj, event):

        from PyQt6.QtCore import QEvent

        if event.type() == QEvent.Type.Enter:

            self.play_effect("hover")

        return super().eventFilter(obj, event)

    # Play a sound effect
    def play_effect(self, name):

        if (
            not self.audio_output.isMuted()
            and name in self.effects
        ):

            self.effects[name].play()

    # Mute or unmute all sounds
    def toggle_sound(self, muted):

        self.audio_output.setMuted(muted)

        for effect in self.effects.values():

            effect.setMuted(muted)

        if muted:

            self.sound_button.setToolTip(
                "Unmute Sound"
            )

        else:

            self.sound_button.setToolTip(
                "Mute Sound"
            )

        self.sound_button.update()

    # Create a dialog window
    def make_dialog(self, title):

        dialog = QDialog(self)

        dialog.setWindowTitle(title)

        dialog.setMinimumWidth(420)

        # Set the dialog style
        dialog.setStyleSheet("""
            QDialog {
                background: #063524;
            }

            QLabel {
                color: #FFE6A0;
                font-size: 15px;
            }

            QPushButton {
                background: #101810;
                color: #FFE6A0;
                border: 1px solid #D4AF37;
                padding: 10px;
                border-radius: 4px;
            }
        """)

        layout = QVBoxLayout(dialog)

        layout.setContentsMargins(
            25, 25, 25, 25
        )

        layout.setSpacing(18)

        # Create the dialog heading
        heading = QLabel(title.upper())

        heading.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        heading.setStyleSheet("""
            font: bold 25px Georgia;
            color: #FFE6A0;
        """)

        layout.addWidget(heading)

        return dialog, layout

    # Open the settings window
    def open_settings(self):

        dialog, layout = self.make_dialog(
            "Settings"
        )

        # Display the current volume
        label = QLabel(
            f"Music volume: "
            f"{round(self.audio_output.volume() * 100)}%"
        )

        # Create the volume slider
        slider = QSlider(
            Qt.Orientation.Horizontal
        )

        slider.setRange(0, 100)

        slider.setValue(
            round(self.audio_output.volume() * 100)
        )

        # Change the music volume
        def change_volume(value):

            self.audio_output.setVolume(
                value / 100
            )

            label.setText(
                f"Music volume: {value}%"
            )

        slider.valueChanged.connect(
            change_volume
        )

        layout.addWidget(label)

        layout.addWidget(slider)

        # Create the Back to Menu button
        back = QPushButton("BACK TO MENU")

        back.clicked.connect(dialog.accept)

        layout.addWidget(back)

        dialog.exec()

    # Open the How to Play window
    def open_help(self):

        dialog, layout = self.make_dialog(
            "How to Play"
        )

        # Display the Blackjack rules
        rules = QLabel(
            "1. Try to get closer to 21 than the "
            "dealer without going over.\n\n"

            "2. Number cards use their face value. "
            "J, Q and K are worth 10. "
            "An Ace is worth 1 or 11.\n\n"

            "3. HIT: Take another card.\n\n"

            "4. STAND: Keep your current hand.\n\n"

            "5. Going over 21 is a bust. "
            "Equal totals normally result in a draw."
        )

        rules.setWordWrap(True)

        layout.addWidget(rules)

        # Create the Back to Menu button
        back = QPushButton("BACK TO MENU")

        back.clicked.connect(dialog.accept)

        layout.addWidget(back)

        dialog.exec()

    # Open the gameplay screen
    def open_game(self):

        # Create the gameplay window
        self.gameplay_window = GameplayWindow(self)

        # Display the gameplay window
        self.gameplay_window.showMaximized()

        # Hide the main menu
        self.hide()


# Start the application
if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MainWindow()

    window.show()

    sys.exit(app.exec())
