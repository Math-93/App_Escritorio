from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QHBoxLayout

app = QApplication([])

window = QWidget()

window.setWindowTitle('Mi primer aplicacion en Python')
window.resize(800, 600)

winner = QLabel(window)
winner.setText('Hola Mundo')
winner.move(100, 100)

button = QPushButton('Generate', window)
button.setText('Un boton :P')
button.text()

line = QVBoxLayout()
line.addWidget(button, alignment = Qt.AlignLeft)
window.setLayout(line)

'''line_h = QHBoxLayout()
line_h.addWidget(winner, alignment = Qt.AlignCenter)
window.setLayout(line_h)'''

window.show()

app.exec_()