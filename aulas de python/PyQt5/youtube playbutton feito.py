from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QHBoxLayout, QRadioButton, QMessageBox

app = QApplication([])
my_win = QWidget()
my_win.resize(1920, 1080)
my_win.setWindowTitle("Desarma a bomba")

question = QLabel("What year did the channel receive the 'gold play button' from YouTube?")
button1 = QRadioButton("2008")
button2 = QRadioButton("2010")
button3 = QRadioButton("2015")
button4 = QRadioButton("sei la")

layout_main = QVBoxLayout()
layout_layer1 = QHBoxLayout()
layout_layer2 = QHBoxLayout()
layout_layer3 = QHBoxLayout()

layout_layer1.addWidget(question, alignment=Qt.AlignCenter)
layout_layer2.addWidget(button1, alignment=Qt.AlignCenter)
layout_layer2.addWidget(button2, alignment=Qt.AlignCenter)
layout_layer3.addWidget(button3, alignment=Qt.AlignCenter)
layout_layer3.addWidget(button4, alignment=Qt.AlignCenter)

layout_main.addLayout(layout_layer1)
layout_main.addLayout(layout_layer2)
layout_main.addLayout(layout_layer3)

my_win.setLayout(layout_main)

def show_win():
    win = QMessageBox()
    win.setText("nice! (a bomba foi desarmada)")
    win.exec_()

def show_lose():
    lose = QMessageBox()
    lose.setText('oh que pena (tens 15 segundos)')
    lose.exec_()

button3.clicked.connect(show_win)
button1.clicked.connect(show_lose)
button2.clicked.connect(show_lose)
button4.clicked.connect(show_lose)

my_win.show()
app.exec_()