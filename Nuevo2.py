from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QMessageBox, QRadioButton)

app = QApplication([])

window = QWidget()
window.setWindowTitle('Quiz')
window.resize(400, 400)

text = QLabel(window)
text.setText('¿En que año fue fundado Algorithmics?')

btn_1 = QRadioButton('2013')
btn_2 = QRadioButton('2010')
btn_3 = QRadioButton('2016')
btn_4 = QRadioButton('2019')

'''layout = QVBoxLayout(window)
layout.addWidget(text, alignment = Qt.AlignCenter)
layout.addWidget(btn_1, alignment = Qt.AlignCenter)
layout.addWidget(btn_2, alignment = Qt.AlignCenter)
layout.addWidget(btn_3, alignment = Qt.AlignCenter)
layout.addWidget(btn_4, alignment = Qt.AlignCenter)'''

layout_1 = QHBoxLayout()
layout_2 = QHBoxLayout()
layout_3 = QHBoxLayout()

layout_1.addWidget(text, alignment = Qt.AlignCenter)
layout_2.addWidget(btn_1, alignment = Qt.AlignCenter)
layout_2.addWidget(btn_2, alignment = Qt.AlignCenter)
layout_3.addWidget(btn_3, alignment = Qt.AlignCenter)
layout_3.addWidget(btn_4, alignment = Qt.AlignCenter)

layout = QVBoxLayout()
layout.addLayout(layout_1)
layout.addLayout(layout_2)
layout.addLayout(layout_3)
window.setLayout(layout)

def show_r():
    right = QMessageBox()
    right.setText('¡Correcto!')
    right.exec_()
def show_w():
    wrong = QMessageBox()
    wrong.setText('Incorrecto...')
    wrong.exec_()

btn_3.clicked.connect(show_r)
btn_1.clicked.connect(show_w)
btn_2.clicked.connect(show_w)
btn_4.clicked.connect(show_w)

window.show()

app.exec_()