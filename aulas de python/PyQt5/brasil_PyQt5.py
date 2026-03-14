from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QVBoxLayout, QGroupBox, QRadioButton, QPushButton, QLabel

# Main Application
app = QApplication([])

# Main Window
window = QWidget()
window.setWindowTitle('Memo Card')
window.resize(400, 400)

def create_question_panel():
    RadioGroupBox = QGroupBox("Answers options:")
    button1 = QRadioButton("Portuguese")
    button2 = QRadioButton("Spanish")
    button3 = QRadioButton("Italian")
    button4 = QRadioButton("Brazilian")
    button_push = QPushButton("Bernardo Volta Por favor")
    
    layout_main_radio = QHBoxLayout()
    layout2 = QVBoxLayout()
    layout3 = QVBoxLayout()
    layout_push = QHBoxLayout()

    layout2.addWidget(button1)
    layout2.addWidget(button2)
    layout3.addWidget(button3)
    layout3.addWidget(button4)
    layout_push.addWidget(button_push)

    layout_main_radio.addLayout(layout2)
    layout_main_radio.addLayout(layout3)
    layout_main_radio.addLayout(layout_push)
    RadioGroupBox.setLayout(layout_main_radio)

    return RadioGroupBox, layout_main_radio, button1, button2, button3, button4, button_push

def create_result_panel():
    MessageBox = QGroupBox("Test result")
    result = QLabel("are you sureee ????????")
    correct = QLabel("estás certo!")
    incorrect = QLabel("estás errado (burro)")

    layout_result = QVBoxLayout()
    layout_result.addWidget(result, alignment=(Qt.AlignLeft | Qt.AlignTop))
    layout_result.addWidget(correct, alignment=(Qt.AlignCenter))
    MessageBox.setLayout(layout_result)
    MessageBox.hide()

    return MessageBox, correct, result

create_result_panel()

RadioGroupBox, layout_main_radio, button4, button3, button2, button1, button_push = create_question_panel()
MessageBox, correct, result = create_result_panel()

def choose_answer():
    if button4.isChecked():
        result.setText("Correct!")
    else:
        result.setText("Incorrect!")
    MessageBox.show()
    RadioGroupBox.hide()

lb_Question = QLabel('The national language of Brazil?')

layout_line1 = QHBoxLayout()
layout_line1.addWidget(lb_Question, alignment=(Qt.AlignHCenter | Qt.AlignVCenter))

layout_line2 = QHBoxLayout()
layout_line2.addWidget(RadioGroupBox)

layout_card = QVBoxLayout()
layout_card.addLayout(layout_line1, stretch=2)
layout_card.addLayout(layout_line2)
layout_card.addLayout(layout_main_radio)

layout_card.addWidget(MessageBox)

window.setLayout(layout_card)

button_push.clicked.connect(choose_answer)

window.show()
app.exec()