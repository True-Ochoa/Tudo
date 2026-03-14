from random import randint
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout

#chaleira forever

app = QApplication([])
my_win = QWidget()

my_win.setWindowTitle("Chaleira nao joga cs, mas faz muito mais que aquecer agua!")
my_win.resize(400, 200)

button = QPushButton("Chalerar o número")
text = QLabel("clique no butão para chalerar o número")
winner = QLabel("?")
layout = QVBoxLayout()

layout.addWidget(text, alignment=Qt.AlignCenter)
layout.addWidget(button, alignment=Qt.AlignCenter)
layout.addWidget(winner, alignment=Qt.AlignCenter)

my_win.setLayout(layout)


def show_winner():
    number = randint(1, 100)
    winner.setText(str(number))
    text.setText("Winner: ")

button.clicked.connect(show_winner)

my_win.show()
app.exec_()

