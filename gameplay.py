# Import libraries
import sys
import os
import random
import re

from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QGraphicsDropShadowEffect
)

from PyQt6.QtCore import (
    Qt, QRect, QRectF, QSize,
    QPropertyAnimation, QVariantAnimation,
    QEasingCurve, pyqtSignal, QTimer
)

from PyQt6.QtGui import (
    QPainter, QColor, QPen, QBrush,
    QFont, QLinearGradient, QRadialGradient,
    QPixmap, QPainterPath
)



from blackjack_logic import BlackjackGame


# Get the assets folder
ASSETS = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "assets"
)

# Set the main colours
GOLD = "#E5C76B"
SOFT_GOLD = "#C5A66A"
CREAM = "#F2EBDD"


# Create floating gold particles
class Particles(QWidget):

    def __init__(self, parent):

        super().__init__(parent)

        self.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents
        )

        self.points = [
            [
                random.random(),
                random.random(),
                random.uniform(1, 2.5),
                random.uniform(0.0003, 0.0012)
            ]
            for _ in range(32)
        ]

        self.timer = QTimer(self)

        self.timer.timeout.connect(
            self.move_particles
        )

        self.timer.start(33)

    # Move the particles upwards
    def move_particles(self):

        for point in self.points:

            point[1] = (
                point[1] - point[3]
            ) % 1

        self.update()

    # Draw the particles
    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        painter.setPen(Qt.PenStyle.NoPen)

        for x, y, radius, speed in self.points:

            px = x * self.width()

            py = y * self.height()

            # Draw the outer glow
            painter.setBrush(
                QColor(255, 215, 100, 25)
            )

            painter.drawEllipse(
                QRectF(
                    px - radius * 2,
                    py - radius * 2,
                    radius * 4,
                    radius * 4
                )
            )

            # Draw the gold particle
            painter.setBrush(
                QColor(255, 230, 150, 130)
            )

            painter.drawEllipse(
                QRectF(
                    px - radius,
                    py - radius,
                    radius * 2,
                    radius * 2
                )
            )


# Create the casino background
class CasinoBackground(QWidget):

    def __init__(self, parent=None):

        super().__init__(parent)

        # Load the optional background
        self.background = QPixmap(
            os.path.join(
                ASSETS,
                "gameplay_background.png"
            )
        )

        # Load the realistic casino chips
        self.chips_image = QPixmap(
            os.path.join(
                ASSETS,
                "casino_chips.png"
            )
        )

        # Create the felt texture
        self.texture = QPixmap(1000, 650)

        self.texture.fill(
            Qt.GlobalColor.transparent
        )

        painter = QPainter(self.texture)

        rng = random.Random(42)

        for _ in range(45000):

            x = rng.randrange(1000)

            y = rng.randrange(650)

            painter.setPen(
                QColor(
                    255, 255, 255,
                    rng.randrange(3, 15)
                )
            )

            painter.drawPoint(x, y)

        painter.end()

    # Draw the casino background
    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        painter.setRenderHint(
            QPainter.RenderHint.SmoothPixmapTransform
        )

        # Use the optional background image
        if not self.background.isNull():

            painter.drawPixmap(
                self.rect(),
                self.background
            )

            painter.scale(
                self.width() / 1280,
                self.height() / 850
            )

        else:

            # Use a fixed virtual canvas
            painter.scale(
                self.width() / 1280,
                self.height() / 850
            )

            # Create the casino atmosphere
            room = QRadialGradient(
                640, 100, 800
            )

            room.setColorAt(
                0, QColor("#18372B")
            )

            room.setColorAt(
                0.4, QColor("#0B2119")
            )

            room.setColorAt(
                1, QColor("#030907")
            )

            painter.fillRect(
                QRectF(0, 0, 1280, 850),
                QBrush(room)
            )

            # Draw the soft casino lights
            painter.setPen(
                Qt.PenStyle.NoPen
            )

            for x in (100, 320, 960, 1180):

                light = QRadialGradient(
                    x, 45, 100
                )

                light.setColorAt(
                    0, QColor(255, 210, 130, 65)
                )

                light.setColorAt(
                    0.3, QColor(255, 170, 45, 25)
                )

                light.setColorAt(
                    1, QColor(255, 170, 45, 0)
                )

                painter.setBrush(
                    QBrush(light)
                )

                painter.drawEllipse(
                    QRectF(
                        x - 100, -55,
                        200, 200
                    )
                )

            # Create the curved table shape
            table = QPainterPath()

            table.moveTo(180, 150)

            table.cubicTo(
                390, 85,
                890, 85,
                1100, 150
            )

            table.cubicTo(
                1300, 210,
                1390, 540,
                1210, 720
            )

            table.cubicTo(
                950, 880,
                330, 880,
                70, 720
            )

            table.cubicTo(
                -110, 540,
                -20, 210,
                180, 150
            )

            table.closeSubpath()

            # Draw the table shadow
            painter.save()

            painter.translate(0, 15)

            painter.setBrush(
                QColor(0, 0, 0, 200)
            )

            painter.setPen(
                Qt.PenStyle.NoPen
            )

            painter.drawPath(table)

            painter.restore()

            # Create the wooden frame
            wood = QLinearGradient(
                0, 130, 0, 850
            )

            wood.setColorAt(
                0, QColor("#654729")
            )

            wood.setColorAt(
                0.2, QColor("#281B11")
            )

            wood.setColorAt(
                0.65, QColor("#49321F")
            )

            wood.setColorAt(
                0.9, QColor("#795635")
            )

            wood.setColorAt(
                1, QColor("#21150D")
            )

            painter.setBrush(
                QBrush(wood)
            )

            painter.setPen(
                QPen(QColor("#98763F"), 3)
            )

            painter.drawPath(table)

            # Create the felt surface
            painter.save()

            painter.translate(640, 460)

            painter.scale(0.96, 0.95)

            painter.translate(-640, -460)

            # Create the dark emerald felt
            felt = QRadialGradient(
                640, 370, 700
            )

            felt.setColorAt(
                0, QColor("#174638")
            )

            felt.setColorAt(
                0.45, QColor("#0D2C23")
            )

            felt.setColorAt(
                1, QColor("#03100C")
            )

            painter.setBrush(
                QBrush(felt)
            )

            # Create the metallic gold rim
            rim = QLinearGradient(
                0, 130, 0, 850
            )

            rim.setColorAt(
                0, QColor("#E8D19A")
            )

            rim.setColorAt(
                0.25, QColor("#94703B")
            )

            rim.setColorAt(
                0.5, QColor("#D4B77B")
            )

            rim.setColorAt(
                0.75, QColor("#80602F")
            )

            rim.setColorAt(
                1, QColor("#D9BE83")
            )

            painter.setPen(
                QPen(QBrush(rim), 4)
            )

            painter.drawPath(table)

            # Apply the felt texture
            painter.save()

            painter.setClipPath(table)

            painter.drawPixmap(
                QRect(0, 110, 1280, 740),
                self.texture
            )

            painter.restore()

            # Add an inner table shadow
            painter.setBrush(
                Qt.BrushStyle.NoBrush
            )

            painter.setPen(
                QPen(QColor(0, 0, 0, 65), 8)
            )

            painter.drawPath(table)

            painter.restore()

        # Draw the realistic casino chips
        if not self.chips_image.isNull():

            painter.drawPixmap(
                QRect(65, 490, 260, 260),
                self.chips_image
            )

        # Draw the original deck of cards
        painter.save()

        painter.translate(1080, 535)

        painter.rotate(-18)

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        # Draw the deck shadow
        for i in range(15, 0, -1):

            painter.setBrush(
                QColor(0, 0, 0, 12)
            )

            painter.drawRoundedRect(
                QRectF(
                    -65 - i / 2 + 8,
                    -95 - i / 2 + 12,
                    130 + i,
                    185 + i
                ),
                10, 10
            )

        # Draw the stacked cards
        for i in range(12):

            painter.setBrush(
                QColor("#E8DDC6")
            )

            painter.setPen(
                QPen(QColor("#887D65"), 1)
            )

            painter.drawRoundedRect(
                QRectF(
                    -65,
                    -75 - i * 2,
                    130,
                    170
                ),
                7, 7
            )

        # Draw the black top card
        painter.setBrush(
            QColor("#101010")
        )

        painter.setPen(
            QPen(QColor(GOLD), 3)
        )

        painter.drawRoundedRect(
            QRectF(-60, -92, 120, 160),
            6, 6
        )

        # Draw the gold spade symbol
        painter.setPen(
            QColor(GOLD)
        )

        painter.setFont(
            QFont("Georgia", 35)
        )

        painter.drawText(
            QRectF(-60, -80, 120, 75),
            Qt.AlignmentFlag.AlignCenter,
            "♠"
        )

        # Draw the Casino Royale text
        painter.setFont(
            QFont(
                "Georgia",
                13,
                QFont.Weight.Bold
            )
        )

        painter.drawText(
            QRectF(-60, -5, 120, 55),
            Qt.AlignmentFlag.AlignCenter,
            "CASINO\nROYALE"
        )

        painter.restore()


# Create the playing cards
class PlayingCard(QWidget):

    def __init__(
        self,
        rank,
        suit,
        hidden=False,
        parent=None
    ):

        super().__init__(parent)

        self.rank = str(rank)

        self.suit = suit

        self.hidden = hidden

        self.image = QPixmap()

        # Find the matching card image
        suit_names = {
            "♠": "spades",
            "♥": "hearts",
            "♣": "clubs",
            "♦": "diamonds"
        }

        rank_names = {
            "A": "ace",
            "K": "king",
            "Q": "queen",
            "J": "jack"
        }

        rank_name = rank_names.get(
            self.rank,
            self.rank
        )

        suit_name = suit_names.get(
            self.suit,
            ""
        )

        filename = (
            f"{rank_name}_of_{suit_name}.png"
        )

        if self.hidden:

            filename = "card_back.png"

        path = os.path.join(
            ASSETS,
            "cards",
            filename
        )

        if os.path.isfile(path):

            self.image.load(path)

        # Create the card shadow
        shadow = QGraphicsDropShadowEffect(self)

        shadow.setBlurRadius(22)

        shadow.setOffset(4, 6)

        shadow.setColor(
            QColor(0, 0, 0, 190)
        )

        self.setGraphicsEffect(shadow)

    # Draw the playing card
    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        painter.setRenderHint(
            QPainter.RenderHint.SmoothPixmapTransform
        )

        # Use the card image when available
        if not self.image.isNull():

            painter.drawPixmap(
                self.rect(),
                self.image
            )

            return

        painter.scale(
            self.width() / 140,
            self.height() / 190
        )

        rect = QRectF(
            1, 1, 138, 188
        )

        # Draw the ivory card
        gradient = QLinearGradient(
            0, 0, 140, 190
        )

        gradient.setColorAt(
            0, QColor("#FFFFFF")
        )

        gradient.setColorAt(
            1, QColor("#E2D8C6")
        )

        painter.setBrush(
            QBrush(gradient)
        )

        painter.setPen(
            QPen(QColor("#FFFFFF"), 1)
        )

        painter.drawRoundedRect(
            rect, 9, 9
        )

        # Draw the hidden card
        if self.hidden:

            painter.setBrush(
                QColor("#101010")
            )

            painter.setPen(
                QPen(QColor(GOLD), 2)
            )

            painter.drawRoundedRect(
                QRectF(7, 7, 126, 176),
                5, 5
            )

            painter.setBrush(
                Qt.BrushStyle.NoBrush
            )

            painter.drawRoundedRect(
                QRectF(13, 13, 114, 164),
                4, 4
            )

            # Draw the decorative pattern
            painter.save()

            painter.setClipRect(
                QRectF(15, 15, 110, 160)
            )

            painter.setPen(
                QPen(
                    QColor(229, 199, 107, 50),
                    1
                )
            )

            for x in range(-190, 200, 15):

                painter.drawLine(
                    x, 0,
                    x + 190, 190
                )

                painter.drawLine(
                    x, 190,
                    x + 190, 0
                )

            painter.restore()

            painter.setPen(
                QColor(GOLD)
            )

            painter.setFont(
                QFont("Georgia", 35)
            )

            painter.drawText(
                QRectF(0, 25, 140, 65),
                Qt.AlignmentFlag.AlignCenter,
                "♠"
            )

            painter.setFont(
                QFont(
                    "Georgia",
                    13,
                    QFont.Weight.Bold
                )
            )

            painter.drawText(
                QRectF(0, 90, 140, 55),
                Qt.AlignmentFlag.AlignCenter,
                "CASINO\nROYALE"
            )

            return

        # Set the suit colour
        colour = (
            "#B51224"
            if self.suit in ("♥", "♦")
            else "#111111"
        )

        painter.setPen(
            QColor(colour)
        )

        # Draw the top rank
        painter.setFont(
            QFont(
                "Georgia",
                23,
                QFont.Weight.Bold
            )
        )

        painter.drawText(
            QRectF(9, 5, 45, 32),
            Qt.AlignmentFlag.AlignLeft,
            self.rank
        )

        # Draw the top suit
        painter.setFont(
            QFont("Segoe UI Symbol", 22)
        )

        painter.drawText(
            QRectF(9, 35, 40, 35),
            Qt.AlignmentFlag.AlignLeft,
            self.suit
        )

        # Draw the centre suit
        painter.setFont(
            QFont("Segoe UI Symbol", 63)
        )

        painter.drawText(
            rect,
            Qt.AlignmentFlag.AlignCenter,
            self.suit
        )

        # Draw the bottom symbols
        painter.save()

        painter.translate(140, 190)

        painter.rotate(180)

        painter.setFont(
            QFont(
                "Georgia",
                23,
                QFont.Weight.Bold
            )
        )

        painter.drawText(
            QRectF(9, 5, 45, 32),
            Qt.AlignmentFlag.AlignLeft,
            self.rank
        )

        painter.setFont(
            QFont("Segoe UI Symbol", 22)
        )

        painter.drawText(
            QRectF(9, 35, 40, 35),
            Qt.AlignmentFlag.AlignLeft,
            self.suit
        )

        painter.restore()


# Create animated luxury buttons
class LuxuryButton(QPushButton):

    def __init__(
        self,
        text,
        parent=None,
        button_type="secondary"
    ):

        super().__init__(text, parent)

        self.button_type = button_type

        self.shine = -1.0

        self.hovered = False

        self.base_geometry = QRect()

        self.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        # Create the main action button
        if button_type == "primary":

            self.setStyleSheet("""
                QPushButton {
                    background: qlineargradient(
                        x1:0, y1:0, x2:0, y2:1,
                        stop:0 #453719,
                        stop:1 #080B08
                    );

                    color: #FFE6A0;
                    font: bold 18px Georgia;
                    border: 2px solid #D4AF37;
                    border-radius: 6px;
                }

                QPushButton:hover {
                    background: #49391C;
                    color: #FFF5CE;
                }

                QPushButton:pressed {
                    background: #A98228;
                    color: black;
                }

                QPushButton:focus {
                    border: 2px solid #FFF5CE;
                }

                QPushButton:disabled {
                    background: #202020;
                    color: #777777;
                    border: 1px solid #555555;
                }
            """)

        # Create the secondary button
        elif button_type == "secondary":

            self.setStyleSheet("""
                QPushButton {
                    background: qlineargradient(
                        x1:0, y1:0, x2:0, y2:1,
                        stop:0 #19291F,
                        stop:1 #080B08
                    );

                    color: #E5C76B;
                    font: bold 18px Georgia;
                    border: 1px solid #B99750;
                    border-radius: 6px;
                }

                QPushButton:hover {
                    background: #302619;
                    color: #FFF5CE;
                }

                QPushButton:pressed {
                    background: #59451F;
                }

                QPushButton:focus {
                    border: 2px solid #FFF5CE;
                }

                QPushButton:disabled {
                    background: #202020;
                    color: #777777;
                    border: 1px solid #555555;
                }
            """)

        # Create the navigation button
        else:

            self.setStyleSheet("""
                QPushButton {
                    background: transparent;
                    color: #C5A66A;
                    font: 15px Georgia;
                    border: none;
                    border-radius: 6px;
                }

                QPushButton:hover {
                    color: #FFF1B0;
                    background: #302619;
                }

                QPushButton:pressed {
                    background: #49371D;
                }

                QPushButton:focus {
                    border: 1px solid #E5C76B;
                }

                QPushButton:disabled {
                    color: #777777;
                }
            """)

        # Create the hover size animation
        self.size_animation = QPropertyAnimation(
            self,
            b"geometry",
            self
        )

        self.size_animation.setDuration(220)

        self.size_animation.setEasingCurve(
            QEasingCurve.Type.OutCubic
        )

        # Create the golden shine animation
        self.shine_animation = QVariantAnimation(
            self
        )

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
            QColor(229, 199, 107, 140)
        )

        self.glow.setBlurRadius(5)

        self.setGraphicsEffect(self.glow)

        # Create the breathing glow
        self.pulse = QVariantAnimation(self)

        self.pulse.setDuration(3000)

        self.pulse.setStartValue(5.0)

        self.pulse.setKeyValueAt(0.5, 18.0)

        self.pulse.setEndValue(5.0)

        self.pulse.setLoopCount(-1)

        self.pulse.valueChanged.connect(
            self.glow.setBlurRadius
        )

        if button_type == "primary":

            self.pulse.start()

    # Save the normal button position
    def set_base_geometry(self, rect):

        self.size_animation.stop()

        self.base_geometry = QRect(rect)

        self.setGeometry(rect)

    # Update the shine position
    def update_shine(self, value):

        self.shine = value

        self.update()

    # Animate the button size
    def animate_geometry(self, rect):

        self.size_animation.stop()

        self.size_animation.setStartValue(
            self.geometry()
        )

        self.size_animation.setEndValue(rect)

        self.size_animation.start()

    # Add hover effects
    def enterEvent(self, event):

        self.hovered = True

        if (
            self.button_type != "navigation"
            and self.isEnabled()
        ):

            self.pulse.pause()

            self.glow.setBlurRadius(23)

            if not self.base_geometry.isNull():

                rect = self.base_geometry.adjusted(
                    -5, -3, 5, 3
                )

                self.animate_geometry(rect)

            self.shine_animation.stop()

            self.shine_animation.start()

        super().enterEvent(event)

    # Reset the hover effects
    def leaveEvent(self, event):

        self.hovered = False

        if not self.base_geometry.isNull():

            self.animate_geometry(
                self.base_geometry
            )

        self.shine_animation.stop()

        self.update_shine(-1.0)

        self.glow.setBlurRadius(5)

        if self.button_type == "primary":

            self.pulse.resume()

        super().leaveEvent(event)

    # Draw the double border and shine
    def paintEvent(self, event):

        super().paintEvent(event)

        if (
            self.button_type == "navigation"
            or not self.isEnabled()
        ):

            return

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        # Draw the inner gold border
        painter.setPen(
            QPen(QColor(GOLD), 1)
        )

        painter.drawRoundedRect(
            self.rect().adjusted(
                5, 5, -6, -6
            ),
            3, 3
        )

        # Calculate the shine position
        x = self.shine * self.width()

        gradient = QLinearGradient(
            x - 45, 0,
            x + 45, 0
        )

        gradient.setColorAt(
            0, QColor(255, 215, 0, 0)
        )

        gradient.setColorAt(
            0.5, QColor(255, 230, 150, 90)
        )

        gradient.setColorAt(
            1, QColor(255, 215, 0, 0)
        )

        painter.fillRect(
            self.rect().adjusted(
                6, 6, -6, -6
            ),
            QBrush(gradient)
        )


# Create animated icon buttons
class IconButton(QPushButton):

    def __init__(
        self,
        kind,
        tooltip,
        parent=None
    ):

        super().__init__(parent)

        self.kind = kind

        filename = "speaker.png" if kind == "sound" else "settings.png"
        self.pixmap = QPixmap(os.path.join(ASSETS, filename))

        self.angle = 0.0

        self.hovered = False

        self.setToolTip(tooltip)

        self.setAccessibleName(tooltip)

        self.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
            }

            QPushButton:focus {
                border: 1px solid #E5C76B;
                border-radius: 5px;
            }
        """)

        # Create the rotation animation
        self.rotation = QVariantAnimation(self)

        self.rotation.setDuration(400)

        self.rotation.setEasingCurve(
            QEasingCurve.Type.OutCubic
        )

        self.rotation.valueChanged.connect(
            self.rotate_icon
        )

        self.toggled.connect(
            lambda checked: self.update()
        )

    # Rotate the icon
    def rotate_icon(self, value):

        self.angle = value

        self.update()

    # Add the hover animation
    def enterEvent(self, event):

        self.hovered = True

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

    # Draw the icon images
    def paintEvent(self, event):

        super().paintEvent(event)

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        painter.setRenderHint(
            QPainter.RenderHint.SmoothPixmapTransform
        )

        painter.translate(
            self.width() / 2,
            self.height() / 2
        )

        painter.rotate(self.angle)

        size = round(
            (27 if self.hovered else 23)
            * min(self.width() / 40, self.height() / 40)
        )

        painter.translate(
            -size / 2,
            -size / 2
        )

        painter.drawPixmap(
            0, 0, size, size, self.pixmap
        )

        # Show a red cross when the sound is muted
        if self.kind == "sound" and self.isChecked():

            painter.setPen(
                QPen(QColor("#FF5555"), 2)
            )

            painter.drawLine(0, 0, size, size)

            painter.drawLine(size, 0, 0, size)


# Create the winning confetti
class Confetti(QWidget):

    def __init__(self, parent):

        super().__init__(parent)

        self.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents
        )

        self.pieces = []

        self.timer = QTimer(self)

        self.timer.timeout.connect(
            self.move_confetti
        )

        self.hide()

    # Start the winning animation
    def start(self):

        self.pieces = [
            [
                random.uniform(0.1, 0.9),
                random.uniform(-0.5, 0),
                random.uniform(0.003, 0.009),
                random.uniform(-0.001, 0.001),
                random.uniform(3, 7),
                random.uniform(0, 360)
            ]
            for _ in range(75)
        ]

        self.show()

        self.raise_()

        self.timer.start(25)

    # Stop the animation
    def stop(self):

        self.timer.stop()

        self.pieces.clear()

        self.hide()

    # Move the confetti
    def move_confetti(self):

        for piece in self.pieces:

            piece[0] += piece[3]

            piece[1] += piece[2]

            piece[5] += 5

        self.pieces = [
            piece
            for piece in self.pieces
            if piece[1] < 1.1
        ]

        if not self.pieces:

            self.stop()

        self.update()

    # Draw the gold confetti
    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        colours = [
            "#E5C76B",
            "#FFF1B0",
            "#B99750",
            "#FFFFFF"
        ]

        for i, piece in enumerate(self.pieces):

            x, y, speed, drift, size, angle = piece

            painter.save()

            painter.translate(
                x * self.width(),
                y * self.height()
            )

            painter.rotate(angle)

            painter.setBrush(
                QColor(colours[i % len(colours)])
            )

            painter.drawRect(
                QRectF(
                    -size / 2,
                    -size,
                    size,
                    size * 2
                )
            )

            painter.restore()


# Create the main gameplay window
class GameplayWindow(QWidget):

    # Signals for the backend
    hit_requested = pyqtSignal()

    stand_requested = pyqtSignal()

    new_round_requested = pyqtSignal()

    back_requested = pyqtSignal()

    def __init__(self, main_window=None):

        super().__init__()

        self.main_window = main_window

        self.setWindowTitle(
            "Casino Royale - Blackjack"
        )

        self.resize(960, 640)

        self.setMinimumSize(640, 425)

        self.setStyleSheet("GameplayWindow { background: #0B2119; }")

        self.setAttribute(
            Qt.WidgetAttribute.WA_DeleteOnClose
        )

        # Store all interface components
        self.components = []

        self.dealer_cards = []

        self.player_cards = []

        self.animations = {}

        self.deal_queue = []

        # Actual Blackjack rules and card state.
        self.game = BlackjackGame()
        self.pending_deal_action = None

        # Create the casino background
        self.background = CasinoBackground(self)

        self.background.lower()

        # Create the floating particles
        self.particles = Particles(self)

        # Create the confetti animation
        self.confetti = Confetti(self)

        # Create the card dealing timer
        self.deal_timer = QTimer(self)

        self.deal_timer.setSingleShot(True)

        self.deal_timer.timeout.connect(
            self.deal_next_card
        )

        # Create the interface
        self.create_interface()

        # Create the title animation
        self.create_title_animation()

        # Update the positions
        self.update_positions()

        # Create the entrance animation
        self.setWindowOpacity(0.0)

        self.entrance = QPropertyAnimation(
            self,
            b"windowOpacity",
            self
        )

        self.entrance.setDuration(850)

        self.entrance.setStartValue(0.0)

        self.entrance.setEndValue(1.0)

        self.entrance.setEasingCurve(
            QEasingCurve.Type.OutCubic
        )

        QTimer.singleShot(
            0,
            self.entrance.start
        )

        # Deal a real opening hand.
        self.start_new_round()

    # Create a gold label
    def create_label(
        self,
        text,
        size,
        x,
        y,
        width,
        height,
        badge=False,
        colour=CREAM,
        bold=False,
        font="Georgia"
    ):

        label = QLabel(text, self)

        label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        weight = "bold" if bold else "normal"

        if badge:

            label.setStyleSheet(f"""
                background: #0B1711;
                color: {colour};
                font: {weight} {size}px '{font}';
                border: 1px solid #A88A50;
                border-radius: 7px;
            """)

        else:

            label.setStyleSheet(f"""
                background: transparent;
                color: {colour};
                font: {weight} {size}px '{font}';
                border: none;
            """)

        self.components.append(
            (label, x, y, width, height)
        )

        return label

    # Create a gameplay button
    def create_button(
        self,
        text,
        x,
        y,
        width,
        height,
        function,
        button_type="secondary"
    ):

        button = LuxuryButton(
            text,
            self,
            button_type
        )

        button.clicked.connect(
            function
        )

        self.connect_sound_effects(button)

        self.components.append(
            (button, x, y, width, height)
        )

        return button

    # Create a small icon button
    def create_icon(
        self,
        kind,
        tooltip,
        x,
        y,
        function
    ):

        button = IconButton(
            kind,
            tooltip,
            self
        )

        button.clicked.connect(function)

        self.connect_sound_effects(button)

        self.components.append(
            (button, x, y, 42, 42)
        )

        return button

    # Create the gameplay interface
    def create_interface(self):

        # Main menu navigation
        self.back_button = self.create_button(
            "❮  Main Menu",
            25, 20, 145, 38,
            self.back_to_menu,
            "navigation"
        )

        # Create the speaker button
        self.sound_button = self.create_icon(
            "sound",
            "Mute Sound",
            1155, 20,
            self.sound_clicked
        )

        self.sound_button.setCheckable(True)

        muted = False

        if self.main_window is not None:

            audio_output = getattr(
                self.main_window,
                "audio_output",
                None
            )

            if audio_output is not None:

                muted = audio_output.isMuted()

        self.sync_sound_state(muted)

        # Keep the music state consistent
        if self.main_window is not None:

            main_sound = getattr(
                self.main_window,
                "sound_button",
                None
            )

            if main_sound is not None:

                main_sound.toggled.connect(
                    self.sync_sound_state
                )

        # Create the settings icon
        self.settings_button = self.create_icon(
            "settings",
            "Settings",
            1205, 20,
            self.open_settings
        )

        # Create the main title
        self.title = self.create_label(
            "CASINO ROYALE",
            34,
            340, 10, 600, 48,
            colour=GOLD,
            bold=True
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

            font: bold 34px Georgia;
        """)

        # Create the subtitle
        self.create_label(
            "──  B L A C K J A C K  ──",
            13,
            390, 58, 500, 25,
            colour=SOFT_GOLD
        )

        # Create the dealer title
        self.create_label(
            "D E A L E R",
            16,
            490, 120, 300, 30,
            colour=CREAM,
            bold=True
        )

        # Create the dealer score
        self.dealer_score = self.create_label(
            "Total: —",
            19,
            490, 150, 300, 30,
            colour=GOLD,
            bold=True
        )

        # Create the player title
        self.create_label(
            "Y O U R  H A N D",
            16,
            490, 395, 300, 30,
            colour=CREAM,
            bold=True
        )

        # Create the player score
        self.player_score = self.create_label(
            "Total: —",
            22,
            555, 635, 170, 38,
            badge=True,
            colour=GOLD,
            bold=True
        )

        # Create the status message
        self.status_label = self.create_label(
            "Preparing your table...",
            15,
            340, 680, 600, 30,
            colour=CREAM,
            font="Segoe UI"
        )

        # Create the Hit button
        self.hit_button = self.create_button(
            "+  HIT",
            455, 720, 175, 42,
            self.on_hit,
            "primary"
        )

        self.hit_button.setToolTip(
            "Draw another card"
        )

        # Create the Stand button
        self.stand_button = self.create_button(
            "STAND",
            650, 720, 175, 42,
            self.on_stand,
            "secondary"
        )

        self.stand_button.setToolTip(
            "Keep your current hand"
        )

        # Create the New Round button
        self.new_round_button = self.create_button(
            "↻  New Round",
            565, 770, 150, 32,
            self.on_new_round,
            "navigation"
        )

        self.new_round_button.setToolTip(
            "Start another round"
        )

        # Disable actions until dealing finishes
        self.set_actions_enabled(False)

        self.new_round_button.setEnabled(False)

    # Create the breathing title glow
    def create_title_animation(self):

        self.title_glow = QGraphicsDropShadowEffect(
            self.title
        )

        self.title_glow.setOffset(0, 0)

        self.title_glow.setColor(
            QColor(255, 215, 80, 160)
        )

        self.title_glow.setBlurRadius(5)

        self.title.setGraphicsEffect(
            self.title_glow
        )

        self.title_animation = QVariantAnimation(
            self
        )

        self.title_animation.setDuration(3500)

        self.title_animation.setStartValue(5.0)

        self.title_animation.setKeyValueAt(
            0.5, 25.0
        )

        self.title_animation.setEndValue(5.0)

        self.title_animation.setLoopCount(-1)

        self.title_animation.valueChanged.connect(
            self.title_glow.setBlurRadius
        )

        self.title_animation.start()

    # Connect the sound effects
    def connect_sound_effects(self, button):

        button.installEventFilter(self)

        button.clicked.connect(
            lambda checked=False:
            self.play_effect("click")
        )

    # Play a sound effect
    def play_effect(self, name):

        if self.main_window is not None:

            if hasattr(
                self.main_window,
                "play_effect"
            ):

                self.main_window.play_effect(name)

    # Detect when the mouse enters a button
    def eventFilter(self, obj, event):

        from PyQt6.QtCore import QEvent

        if event.type() == QEvent.Type.Enter:

            self.play_effect("hover")

        return super().eventFilter(obj, event)



    # Convert the virtual positions
    def scaled_rect(
        self,
        x,
        y,
        width,
        height
    ):

        scale = min(
            self.width() / 1280,
            self.height() / 850
        )

        offset_x = (self.width() - 1280 * scale) / 2

        offset_y = (self.height() - 850 * scale) / 2

        return QRect(
            round(offset_x + x * scale),
            round(offset_y + y * scale),
            round(width * scale),
            round(height * scale)
        )

    def scale_widget_font(self, widget):

        scale = min(
            self.width() / 1280,
            self.height() / 850
        )

        current = widget.styleSheet()

        if current != getattr(widget, "_scaled_style", None):
            widget._original_style = current

        original = getattr(
            widget,
            "_original_style",
            current
        )

        scaled = re.sub(
            r"(font:\s*(?:bold\s+|normal\s+)?)(\d+)px",
            lambda match: match.group(1) + str(
                max(9, round(int(match.group(2)) * scale))
            ) + "px",
            original
        )

        if scaled != current:
            widget.setStyleSheet(scaled)

        widget._scaled_style = scaled

    # Update the interface positions
    def update_positions(self):

        canvas = self.scaled_rect(
            0, 0, 1280, 850
        )

        self.background.setGeometry(self.rect())

        self.particles.setGeometry(self.rect())

        self.confetti.setGeometry(self.rect())

        for widget, x, y, w, h in self.components:

            rect = self.scaled_rect(
                x, y, w, h
            )

            self.scale_widget_font(widget)

            if isinstance(widget, LuxuryButton):

                widget.set_base_geometry(rect)

            else:

                widget.setGeometry(rect)

        self.position_hand(
            self.dealer_cards,
            190,
            False
        )

        self.position_hand(
            self.player_cards,
            435,
            True
        )

        self.player_score.raise_()



    # Calculate the card positions
    def hand_rects(
        self,
        count,
        y,
        player
    ):

        width = 145 if player else 125

        height = 190 if player else 170

        gap = 18

        if count > 1:

            step = min(
                width + gap,
                (650 - width) / (count - 1)
            )

        else:

            step = width + gap

        total_width = (
            width + max(0, count - 1) * step
        )

        start_x = 640 - total_width / 2

        return [

            self.scaled_rect(
                start_x + i * step,
                y,
                width,
                height
            )

            for i in range(count)
        ]

    # Position the cards
    def position_hand(
        self,
        cards,
        y,
        player
    ):

        rects = self.hand_rects(
            len(cards),
            y,
            player
        )

        for card, rect in zip(cards, rects):

            if card in self.animations:

                animation = self.animations.pop(card)

                animation.stop()

                animation.deleteLater()

            card.setGeometry(rect)

    # Remove the old cards
    def clear_hand(self, cards):

        for card in cards:

            if card in self.animations:

                animation = self.animations.pop(card)

                animation.stop()

                animation.deleteLater()

            card.hide()

            card.deleteLater()

        cards.clear()

    # Add a new card
    def add_card(
        self,
        hand,
        rank,
        suit,
        hidden=False
    ):

        player = hand == "player"

        cards = (
            self.player_cards
            if player
            else self.dealer_cards
        )

        y = 435 if player else 190

        card = PlayingCard(
            rank,
            suit,
            hidden,
            self
        )

        cards.append(card)

        rects = self.hand_rects(
            len(cards),
            y,
            player
        )

        # Move the existing cards
        for old_card, rect in zip(
            cards[:-1],
            rects[:-1]
        ):

            if old_card in self.animations:

                old_animation = (
                    self.animations.pop(old_card)
                )

                old_animation.stop()

                old_animation.deleteLater()

            old_card.setGeometry(rect)

        # Get the final card position
        target = rects[-1]

        # Start from the deck position
        start = self.scaled_rect(
            1050, 460, 75, 100
        )

        card.setGeometry(start)

        card.show()

        card.raise_()

        # Create the dealing animation
        animation = QPropertyAnimation(
            card,
            b"geometry",
            self
        )

        animation.setDuration(550)

        animation.setStartValue(start)

        animation.setEndValue(target)

        animation.setEasingCurve(
            QEasingCurve.Type.OutCubic
        )

        self.animations[card] = animation

        # Remove the completed animation
        def finish():

            self.animations.pop(card, None)

            animation.deleteLater()

        animation.finished.connect(finish)

        animation.start()

        self.player_score.raise_()

        return card

    # Start a fresh Blackjack round.
    def start_new_round(self):

        self.deal_timer.stop()
        self.confetti.stop()

        self.clear_hand(self.dealer_cards)
        self.clear_hand(self.player_cards)

        # The engine creates and shuffles a fresh 52-card deck.
        opening_deals = self.game.start_round()

        self.set_actions_enabled(False)
        self.new_round_button.setEnabled(False)
        self.update_scores("—", "—")
        self.set_status("Dealing cards...")

        self.deal_queue = [
            (
                deal.hand,
                deal.card.rank.value,
                deal.card.suit.symbol,
                deal.hidden
            )
            for deal in opening_deals
        ]

        self.pending_deal_action = "initial"
        self.deal_next_card()

    # Keep the old method name as a compatibility alias.
    def show_demo_cards(self):

        self.start_new_round()

    # Deal one queued card and wait for its animation before continuing.
    def deal_next_card(self):

        if not self.deal_queue:
            self.finish_deal_sequence()
            return

        hand, rank, suit, hidden = self.deal_queue.pop(0)

        self.add_card(
            hand,
            rank,
            suit,
            hidden
        )

        self.deal_timer.start(600)

    # Update the scores and perform the action waiting for the deal animation.
    def finish_deal_sequence(self):

        action = self.pending_deal_action
        self.pending_deal_action = None

        if action == "initial":

            if self.game.result is not None:
                # A natural Blackjack ends the round before the player acts.
                self.reveal_dealer_hole_card()
                self.update_scores(
                    self.game.dealer_value.total,
                    self.game.player_value.total
                )
                self.show_result(self.game.result)
                return

            self.update_live_scores()
            self.set_status("Your turn — choose HIT or STAND")
            self.set_actions_enabled(True)
            self.new_round_button.setEnabled(False)
            return

        if action == "hit":

            if self.game.result == BlackjackGame.BUST:
                self.reveal_dealer_hole_card()
                self.update_scores(
                    self.game.dealer_value.total,
                    self.game.player_value.total
                )
                self.show_result(self.game.result)
                return

            self.update_live_scores()

            # Reaching 21 automatically ends the player's turn.
            if self.game.player_value.total == 21:
                self.set_status("21 — dealer's turn")
                self.begin_dealer_turn()
            else:
                self.set_status("Choose HIT to take another card or STAND")
                self.set_actions_enabled(True)
            return

        if action == "dealer":

            self.update_scores(
                self.game.dealer_value.total,
                self.game.player_value.total
            )
            self.show_result(self.game.result or BlackjackGame.PUSH)

    # Show the player's total and only the dealer's visible up-card.
    def update_live_scores(self):

        player_total = self.game.player_value.total

        if len(self.dealer_cards) >= 2 and self.dealer_cards[1].hidden:
            up_card_value = self.game.dealer_hand[0].value
            dealer_total = f"{up_card_value} + ?"
        else:
            dealer_total = self.game.dealer_value.total

        self.update_scores(dealer_total, player_total)

    # Turn the dealer's face-down card face-up.
    def reveal_dealer_hole_card(self):

        if len(self.dealer_cards) < 2:
            return

        old_card = self.dealer_cards[1]

        if not old_card.hidden:
            return

        replacement = PlayingCard(
            old_card.rank,
            old_card.suit,
            hidden=False,
            parent=self
        )

        replacement.setGeometry(old_card.geometry())
        replacement.show()
        replacement.raise_()

        self.dealer_cards[1] = replacement
        old_card.hide()
        old_card.deleteLater()

        self.position_hand(
            self.dealer_cards,
            190,
            False
        )

    # Complete the dealer's turn and animate any additional dealer cards.
    def begin_dealer_turn(self):

        if self.game.state != BlackjackGame.PLAYER_TURN:
            return

        self.set_actions_enabled(False)
        self.reveal_dealer_hole_card()
        self.set_status("Dealer's turn...")

        dealer_cards = self.game.stand()

        self.deal_queue = [
            ("dealer", card.rank.value, card.suit.symbol, False)
            for card in dealer_cards
        ]

        self.pending_deal_action = "dealer"

        if self.deal_queue:
            self.deal_next_card()
        else:
            self.finish_deal_sequence()

    # Update the scores
    def update_scores(
        self,
        dealer_total,
        player_total
    ):

        self.dealer_score.setText(
            f"Total: {dealer_total}"
        )

        self.player_score.setText(
            f"Total: {player_total}"
        )

    # Update the status message
    def set_status(self, message):

        self.status_label.setText(
            message
        )

        self.status_label.setStyleSheet("""
            background: transparent;
            color: #E0D9C8;
            font: 15px 'Segoe UI';
            border: none;
        """)
        self.scale_widget_font(self.status_label)
        self.status_label.setGraphicsEffect(None)


    # Enable or disable the action buttons
    def set_actions_enabled(self, enabled):

        self.hit_button.setEnabled(
            enabled
        )

        self.stand_button.setEnabled(
            enabled
        )

        if enabled:

            self.hit_button.pulse.start()

        else:

            self.hit_button.pulse.stop()

            self.hit_button.glow.setBlurRadius(0)

    # Display the final game result
    def show_result(self, result):

        self.deal_timer.stop()

        self.deal_queue.clear()

        self.confetti.stop()

        result = result.upper()

        # Display the winning result
        if result == "WIN":

            message = "♠  YOU WIN!  ♠"

            colour = "#FFE08A"

            self.confetti.start()

        # Display the losing result
        elif result == "LOSE":

            message = "Dealer Wins"

            colour = "#FF7777"

        # Display the bust result
        elif result == "BUST":

            message = "Bust — Over 21"

            colour = "#FF7777"

        # Display the draw result
        else:

            message = "Push — Draw"

            colour = GOLD

        self.status_label.setText(
            message
        )

        self.status_label.setStyleSheet(f"""
            background: transparent;
            color: {colour};
            font: bold 23px Georgia;
            border: none;
        """)

        # Create the result glow
        result_glow = QGraphicsDropShadowEffect(
            self.status_label
        )

        result_glow.setOffset(0, 0)

        result_glow.setBlurRadius(20)

        result_glow.setColor(
            QColor(colour)
        )

        self.status_label.setGraphicsEffect(
            result_glow
        )

        self.set_actions_enabled(False)

        self.new_round_button.setEnabled(True)

    # Give the player another card.
    def on_hit(self):

        if self.game.state != BlackjackGame.PLAYER_TURN:
            return

        try:
            card = self.game.hit()
        except RuntimeError:
            return

        self.set_actions_enabled(False)
        self.set_status("Dealing your card...")

        self.deal_queue = [
            ("player", card.rank.value, card.suit.symbol, False)
        ]

        self.pending_deal_action = "hit"
        self.deal_next_card()
        self.hit_requested.emit()

    # Keep the current hand and let the dealer finish the round.
    def on_stand(self):

        self.begin_dealer_turn()
        self.stand_requested.emit()

    # Start another round after the previous result.
    def on_new_round(self):

        self.start_new_round()
        self.new_round_requested.emit()

    # Synchronise the sound state
    def sync_sound_state(self, muted):

        self.sound_button.setChecked(muted)

        self.sound_button.setToolTip(
            "Unmute Sound"
            if muted
            else "Mute Sound"
        )

        self.sound_button.update()

    # Control the background music
    def sound_clicked(self, checked):

        if self.main_window is not None:

            main_sound = getattr(
                self.main_window,
                "sound_button",
                None
            )

            if main_sound is not None:

                main_sound.setChecked(checked)

            elif hasattr(
                self.main_window,
                "toggle_sound"
            ):

                self.main_window.toggle_sound(
                    checked
                )

        self.sync_sound_state(checked)

    # Open the settings window
    def open_settings(self):

        if self.main_window is not None:

            if hasattr(
                self.main_window,
                "open_settings"
            ):

                self.main_window.open_settings()

    # Return to the main menu
    def back_to_menu(self):

        self.back_requested.emit()

        self.close()

    # Resize the interface
    def resizeEvent(self, event):

        super().resizeEvent(event)

        if hasattr(self, "player_score"):

            self.update_positions()

    # Return to the main menu when closing
    def closeEvent(self, event):

        self.deal_timer.stop()

        self.particles.timer.stop()

        self.confetti.stop()

        self.title_animation.stop()

        for animation in list(
            self.animations.values()
        ):

            animation.stop()

        self.animations.clear()

        if self.main_window is not None:

            # Match the gameplay window size and position
            if self.isMaximized():

                self.main_window.showMaximized()

            else:

                self.main_window.showNormal()

                self.main_window.setGeometry(
                    self.geometry()
                )

        super().closeEvent(event)


# Test the gameplay screen
if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = GameplayWindow()

    window.show()

    sys.exit(app.exec())