from PyQt6.QtWidgets import QMainWindow, QFrame, QGridLayout, QLabel, QPushButton
from modules.app import app 
from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QScrollArea, QWidget
from PyQt6.QtGui import QMouseEvent, QKeyEvent
from datetime import datetime, timedelta, timezone
from PyQt6.QtCore import pyqtSignal



class CityCards(QFrame):
    clicked = pyqtSignal()

    def __init__(self, city_name, parent=None):
        super().__init__(parent=parent)

        self.city_name = city_name
        self.setFixedHeight(90)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        self.row = QHBoxLayout(self)
        self.left = QVBoxLayout()

        self.name_label = QLabel(city_name)
        self.time_label = QLabel("--:--")
        self.description_label = QLabel("Завантаження...")

        self.left.addWidget(self.name_label)
        self.left.addWidget(self.time_label)
        self.left.addWidget(self.description_label)

        self.right = QVBoxLayout()
        self.temperature_label = QLabel("--°C")
        self.temperature_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.minmax_label = QLabel("Max: --°C, Min: --°C")
        self.minmax_label.setAlignment(Qt.AlignmentFlag.AlignRight)

        self.right.addWidget(self.temperature_label)
        self.right.addWidget(self.minmax_label)

        self.row.addLayout(self.left)
        self.row.addLayout(self.right)
        self.set_selected(False)

    def update_weather(self, data):
        main = data["main"]
        weather = data["weather"][0]

        temperature = round(main["temp"])
        max_temperature = round(main["temp_max"])
        min_temperature = round(main["temp_min"])

        self.temperature_label.setText(f"{temperature}°C")
        self.minmax_label.setText(
            f"Max: {max_temperature}°C, Min: {min_temperature}°C"
        )
        self.description_label.setText(weather["description"].capitalize())

        city_timezone = timezone(timedelta(seconds=data["timezone"]))
        local_time = datetime.now(city_timezone)
        self.time_label.setText(local_time.strftime("%H:%M"))

    def set_selected(self, selected):
        if selected:
            self.name_label.setText(f"📍 {self.city_name}")
            self.setStyleSheet(
                "background-color: #5D8AA8; border: 2px solid #FFD700; "
                "border-radius: 10px; color: white;"
            )
        else:
            self.name_label.setText(self.city_name)
            self.setStyleSheet(
                "background-color: #003153; border: 2px solid transparent; "
                "border-radius: 10px; color: white;"
            )

    def mousePressEvent(self, event: QMouseEvent):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit()
        super().mousePressEvent(event)