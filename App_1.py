from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QHBoxLayout, QVBoxLayout,QGroupBox, QRadioButton,
                             QPushButton, QLabel, QListWidget, QLineEdit)
from P import *
from App_2 import *

app = QApplication([])

class Main_Win(QWidget):
    def __init__(self):
        super().__init__()
        self.set_appear()
        self.initUI()
        self.connects()
        self.show()

    def set_appear(self):
        self.setWindowTitle(title)
        self.resize(width, height)
        self.move(x, y)

    def initUI(self):
        self.hello = QLabel(text_1)
        self.instruction = QLabel(text_2)
        self.button = QPushButton(text_3)
        self.layout = QVBoxLayout()
        self.layout.addWidget(self.hello)
        self.layout.addWidget(self.instruction)
        self.layout.addWidget(self.button)
        self.setLayout(self.layout)

    def connects(self):
        self.button.clicked.connect(self.next_click)

    def next_click(self):
        self.hide()
        self.tw = TestWin()

window_1 = Main_Win()
app.exec_()