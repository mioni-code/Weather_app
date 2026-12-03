from PyQt6.QtWidgets import QMainWindow, QFrame, QGridLayout, QLabel, QPushButton
from modules.app import app 
from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QScrollArea, QWidget
from PyQt6.QtGui import QMouseEvent, QKeyEvent
from modules.citylist import CityList
from modules.citycards import CityCards


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.WIDTH_WINDOW = 1200
        self.HEIGHT_WINDOW  = 800
        
        primary_screen = app.primaryScreen()
        screen_size = primary_screen.size()
        width_screen = screen_size.width()
        height_screen = screen_size.height()

        self.setGeometry(
            (width_screen // 2) - (self.WIDTH_WINDOW // 2), 
            (height_screen // 2) - (self.HEIGHT_WINDOW // 2), 
            self.WIDTH_WINDOW, 
            self.HEIGHT_WINDOW
        )
        
        self.setStyleSheet("background: qlineargradient(x1:1, y1:0, x2:0, y2:1, stop:0 #FFDA3D, stop:1 #88CCEE);")

        
        self.main_frame = QFrame(parent=self)
        self.main_frame.setFixedSize( self.WIDTH_WINDOW, self.HEIGHT_WINDOW)
        self.main_frame.setStyleSheet("background: qlineargradient(x1:1, y1:0, x2:0, y2:1, stop:0 #FFDA3D, stop:1 #88CCEE);")

        self.main_layout = QHBoxLayout(self.main_frame)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        

        self.frame_cities = CityList(parent = self.main_frame)
        self.frame_cities.setStyleSheet("""background-color: rgba(0, 0, 0, 102)""")
        self.frame_cities.setFixedSize(370, 800)
        self.main_layout.addWidget(self.frame_cities)
        
        self.frame_data_info = QFrame(parent=self.main_frame)
        self.frame_data_info.setStyleSheet("background: transparent;")
        self.frame_data_info.setFixedSize(828, 800)
        self.main_layout.addWidget(self.frame_data_info)
        
        self.frame_data_info_layout = QVBoxLayout(self.frame_data_info)
        self.frame_data_info_layout.setContentsMargins(20, 20, 20, 20)
        self.frame_data_info_layout.setSpacing(10)
        
        self.settings_frame = QFrame(parent=self.frame_data_info)
        self.settings_frame.setStyleSheet("background-color: rgba(0, 0, 0, 102);")
        self.settings_frame.setFixedSize(788, 36)
        self.frame_data_info_layout.addWidget(self.settings_frame)
        
        self.current_weather_frame = QFrame(parent=self.frame_data_info)
        self.current_weather_frame.setStyleSheet("background-color: rgba(0, 0, 0, 102);")
        self.current_weather_frame.setFixedSize(788, 303)
        self.frame_data_info_layout.addWidget(self.current_weather_frame)
        
        self.next_days_weather_frame = QFrame(parent=self.frame_data_info)
        self.next_days_weather_frame.setStyleSheet("background-color: rgba(0, 0, 0, 102);") 
        self.next_days_weather_frame.setFixedSize(788, 303)
        self.frame_data_info_layout.addWidget(self.next_days_weather_frame)
        

        
        
main_window = MainWindow()





    


# создаем файл CityCards туда класс 
#создаем айл CityList туда класс
# создаем файл weather_api там будет апи