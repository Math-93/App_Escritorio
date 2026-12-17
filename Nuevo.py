from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout
from random import randint

app = QApplication([])

window = QWidget()
window.setWindowTitle('Winner Identirfier')
window.resize(300, 150)

button = QPushButton('Generar', window)

text = QLabel(window)
text.setText('Presiona para ver al ganador')
text_2 = QLabel(window)
text_2.setText('?')

line = QVBoxLayout(window)
line.addWidget(text, alignment = Qt.AlignCenter)
line.addWidget(text_2, alignment = Qt.AlignCenter)
line.addWidget(button, alignment = Qt.AlignCenter)

def show_w():
    num = randint(0, 100)
    text.setText('¡Ganador!')
    text_2.setText(str(num))

button.clicked.connect(show_w)

window.show()

app.exec_()