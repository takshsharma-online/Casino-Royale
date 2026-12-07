
# Import libraries needed for the GUI
import sys
import os
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout, QPushButton
from PyQt6.QtCore import Qt, QVariantAnimation, QSize, QEasingCurve
from PyQt6.QtGui import QPainter, QPen, QColor, QLinearGradient, QBrush


# Create a button with animation
class AnimatedButton(QPushButton):

    def __init__(self, text):
        super().__init__(text)

        # Set the normal size of the button
        self.setFixedSize(250, 50)

        # Change the mouse cursor to a pointing hand
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        # Create the animation for the button
        self.animation = QVariantAnimation(self)

        # Set the animation time
        self.animation.setDuration(350)

        # Make the animation smoother
        self.animation.setEasingCurve(QEasingCurve.Type.OutCubic)

        # Change the button size during the animation
        self.animation.valueChanged.connect(self.setFixedSize)

        # Set the starting position of the shine
        self.shine_position = -1.0

        # Create the shine animation
        self.shine_animation = QVariantAnimation(self)

        # Set the shine animation time
        self.shine_animation.setDuration(700)

        # Set the movement of the shine
        self.shine_animation.setStartValue(-1.0)
        self.shine_animation.setEndValue(2.0)

        # Update the shine during the animation
        self.shine_animation.valueChanged.connect(self.update_shine)

    # Make the button bigger when the mouse enters
    def enterEvent(self, event):
        self.animation.stop()
        self.animation.setStartValue(self.size())
        self.animation.setEndValue(QSize(280, 56))
        self.animation.start()

        # Start the shine animation
        self.shine_animation.stop()
        self.shine_animation.start()

        super().enterEvent(event)

    # Update the position of the shine
    def update_shine(self, value):
        self.shine_position = value
        self.update()

    # Return the button to its normal size
    def leaveEvent(self, event):
        self.animation.stop()
        self.animation.setStartValue(self.size())
        self.animation.setEndValue(QSize(250, 50))
        self.animation.start()

        # Stop and reset the shine
        self.shine_animation.stop()
        self.shine_position = -1.0
        self.update()

        super().leaveEvent(event)

    # Draw the inner border and shine effect
    def paintEvent(self, event):
        super().paintEvent(event)

        # Create a painter
        painter = QPainter(self)

        # Make the drawing smoother
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Draw the inner gold border
        painter.setPen(QPen(QColor("gold"), 1))
        painter.drawRoundedRect(
            self.rect().adjusted(5, 5, -6, -6), 2, 2
        )

        # Calculate the position of the shine
        x = self.shine_position * self.width()

        # Create the gold light gradient
        gradient = QLinearGradient(x - 50, 0, x + 50, 0)

        # Set the colours of the shine
        gradient.setColorAt(0, QColor(255, 215, 0, 0))
        gradient.setColorAt(0.5, QColor(255, 215, 0, 130))
        gradient.setColorAt(1, QColor(255, 215, 0, 0))

        # Draw the moving shine inside the button
        painter.fillRect(
            self.rect().adjusted(6, 6, -6, -6),
            QBrush(gradient)
        )

        painter.end()


# To create the main window for the game
class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        # Set the title of the window
        self.setWindowTitle("Casino Royale - Blackjack")

        # Set the size of the window
        self.resize(1000, 650)

        # Set the background colour
        self.setStyleSheet("QMainWindow { background-color: darkgreen; }")

        # Create a widget for the main menu
        self.central_widget = QWidget()

        # Set the name of the main menu widget
        self.central_widget.setObjectName("main_menu")

        # Get the location of the background image
        background_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "assets",
            "background_image.png"
        )

        # Change the path format for the stylesheet
        background_path = background_path.replace("\\", "/")

        # Add the background image to the main menu
        self.central_widget.setStyleSheet(f"""
            QWidget#main_menu {{
                border-image: url("{background_path}") 0 0 0 0 stretch stretch;
            }}
        """)

        # Set the main widget
        self.setCentralWidget(self.central_widget)

        # Create a vertical layout
        self.layout = QVBoxLayout()

        # Set the space between widgets
        self.layout.setSpacing(20)

        # Set the space around the menu
        self.layout.setContentsMargins(40, 40, 40, 40)

        # Keep the menu items in the centre
        self.layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Create the card symbols
        self.card_symbols = QLabel("♠  ♥  ♣  ♦")

        # Set the symbols to centre
        self.card_symbols.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Set the colour and size of the symbols
        self.card_symbols.setStyleSheet(
            "background-color: transparent;"
            "color: gold;"
            "font-size: 30px;"
        )

        # Add the card symbols to the layout
        self.layout.addWidget(self.card_symbols)

        # Create the game title
        self.title = QLabel("CASINO ROYALE")

        # Set the title to centre
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Set the colour and size of the title
        self.title.setStyleSheet(
            "background-color: transparent;"
            "color: gold;"
            "font-family: Georgia;"
            "font-size: 48px;"
            "font-weight: bold;"
        )

        # Add the title to the layout
        self.layout.addWidget(self.title)

        # Create the game subtitle
        self.subtitle = QLabel("───  B L A C K J A C K  ───")

        # Set the subtitle to centre
        self.subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Set the colour and size of the subtitle
        self.subtitle.setStyleSheet(
            "background-color: transparent;"
            "color: gold;"
            "font-family: Georgia;"
            "font-size: 16px;"
        )

        # Add the subtitle to the layout
        self.layout.addWidget(self.subtitle)

        # Add space before the menu buttons
        self.layout.addSpacing(15)

        # Create a royal style for all menu buttons
        button_style = """
            QPushButton {
                background-color: black;
                color: gold;
                font-family: Georgia;
                font-size: 20px;
                font-weight: bold;
                border: 2px solid gold;
                border-radius: 5px;
            }

            QPushButton:hover {
                background-color: black;
                color: gold;
                border: 2px solid gold;
            }

            QPushButton:pressed {
                background-color: darkgoldenrod;
                color: black;
            }
        """

        # Create the play game button
        self.play_button = AnimatedButton("♠   PLAY GAME")

        # Set the style of the play button
        self.play_button.setStyleSheet(button_style)

        # Add the button to the layout
        self.layout.addWidget(
            self.play_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        # Create the how to play button
        self.help_button = AnimatedButton("♥   HOW TO PLAY")

        # Set the style of the help button
        self.help_button.setStyleSheet(button_style)

        # Add the button to the layout
        self.layout.addWidget(
            self.help_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        # Create the settings button
        self.settings_button = AnimatedButton("♣   SETTINGS")

        # Set the style of the settings button
        self.settings_button.setStyleSheet(button_style)

        # Add the button to the layout
        self.layout.addWidget(
            self.settings_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        # Create the exit button
        self.exit_button = AnimatedButton("♦   EXIT")

        # Set the style of the exit button
        self.exit_button.setStyleSheet(button_style)

        # Add the button to the layout
        self.layout.addWidget(
            self.exit_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        # Set the layout for the main widget
        self.central_widget.setLayout(self.layout)


# Create the application
app = QApplication(sys.argv)

# Create the main window
window = MainWindow()

# Show the window
window.show()

# Keep the application running
sys.exit(app.exec())
