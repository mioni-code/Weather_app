from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from modules.citycards import CityCards
from modules.weather_api import get_weather_data


class CityList(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent=parent)

        self.setFixedSize(324, 800)
        self.setStyleSheet("background-color: #5D8AA8; border: none")
        self.dark_icon = True
        self.cards = []

        layout = QVBoxLayout(self)
        top = QHBoxLayout()
        self.theme_button = QPushButton("🌙")
        self.theme_button.setFixedSize(40, 28)
        self.theme_button.clicked.connect(self.change_icon)
        top.addWidget(self.theme_button)
        top.setAlignment(Qt.AlignmentFlag.AlignRight)
        layout.addLayout(top)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        content = QWidget()
        cards_layout = QVBoxLayout(content)

        cities = [
            "Дніпро,UA",
            "Київ,UA",
            "Львів,UA",
            "Чернівці,UA",
            "Чернігів,UA",
            "Одеса,UA",
            "Харків,UA",
            "Полтава,UA",
            "Житомир,UA",
            "Вінниця,UA",
        ]

        for city_query in cities:
            city_name = city_query.split(",", 1)[0]
            card = CityCards(city_name)
            card.clicked.connect(lambda checked=False, selected_card=card: self.select_card(selected_card))
            cards_layout.addWidget(card)
            self.cards.append(card)
            self.load_weather(card, city_query)

        cards_layout.addStretch()
        scroll_area.setWidget(content)
        layout.addWidget(scroll_area)

        if self.cards:
            self.select_card(self.cards[0])

    def load_weather(self, card, city_query):
        try:
            data = get_weather_data(city_query)
            card.update_weather(data)
        except Exception as error:
            card.description_label.setText("Не вдалося завантажити")
            print(f"Weather API error for {card.city_name}: {error}")

    def select_card(self, selected_card):
        for card in self.cards:
            card.set_selected(card is selected_card)

    def change_icon(self):
        self.dark_icon = not self.dark_icon
        self.theme_button.setText("🌙" if self.dark_icon else "☀️")