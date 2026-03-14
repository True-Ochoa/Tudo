from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QVBoxLayout, QGroupBox, QButtonGroup, QRadioButton, QPushButton, QLabel
from random import shuffle
 
app = QApplication([])
 
class Question():
    def __init__(self, question, correct_answer, incorrect_answer1, incorrect_answer2, incorrect_answer3):
        self.question = question
        self.correct_answer = correct_answer
        self.incorrect_answer1 = incorrect_answer1
        self.incorrect_answer2 = incorrect_answer2
        self.incorrect_answer3 = incorrect_answer3
 
 
questions_List = []
questions_List.append(Question('The state language of Brazil', 'Brazilian','Russian','Spanish', 'Italian'))
questions_List.append(Question('Which color does not appear on the America flag?','Green','White','Blue','Red'))
questions_List.append(Question('What is the most used programming language?', 'Python', 'Assembly','Java','CS'))
 
 
def create_question_panel():
    RadioGroupBox = QGroupBox("Answer options:")
    rbtn_1 = QRadioButton('Portuguese')
    rbtn_2 = QRadioButton('Spanish')
    rbtn_3 = QRadioButton('Italian')
    rbtn_4 = QRadioButton('Brazilian')
 
    RadioGroup = QButtonGroup()
    RadioGroup.addButton(rbtn_1)
    RadioGroup.addButton(rbtn_2)
    RadioGroup.addButton(rbtn_3)
    RadioGroup.addButton(rbtn_4)
 
    layout_options = QHBoxLayout()
    layout_2 = QVBoxLayout()
    layout_3 = QVBoxLayout()
 
    layout_2.addWidget(rbtn_1)
    layout_2.addWidget(rbtn_2)
    layout_3.addWidget(rbtn_3)
    layout_3.addWidget(rbtn_4)
 
    layout_options.addLayout(layout_2)
    layout_options.addLayout(layout_3)
 
    RadioGroupBox.setLayout(layout_options)
 
    answers = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]
 
    return RadioGroupBox, answers, rbtn_1, rbtn_2, rbtn_3, rbtn_4, RadioGroup
 
RadioGroupBox, answers, rbtn_1, rbtn_2, rbtn_3, rbtn_4, RadioGroup = create_question_panel()
 
def create_result_panel():
    AnswersGroup = QGroupBox('Test result')
    lb_result = QLabel("Are you sure???")
 
    lb_Correct = QLabel()
 
    layout_result = QVBoxLayout()
    layout_result.addWidget(lb_result, alignment=(Qt.AlignLeft | Qt.AlignTop))
    layout_result.addWidget(lb_result, alignment=(Qt.AlignCenter))
 
    AnswersGroup.setLayout(layout_result)
    AnswersGroup.hide()
 
    return AnswersGroup, lb_result, lb_Correct
 
AnswersGroup, lb_result, lb_Correct = create_result_panel()
 
lb_Question = QLabel('The most difficult question in the world!') # question text
btn_ok = QPushButton('Answer')
 
def create_layout():
    layout_line1 = QHBoxLayout()
    layout_line1.addWidget(lb_Question, alignment=(Qt.AlignHCenter | Qt.AlignVCenter))
 
    #show button
    layout_line3 = QVBoxLayout()
    layout_line3.addWidget(btn_ok, stretch=2)
 
    #Show Options
    layout_line2 = QHBoxLayout()
    layout_line2.addWidget(RadioGroupBox)
    layout_line2.addWidget(AnswersGroup)
 
    layout_card = QVBoxLayout()
    layout_card.addLayout(layout_line1, stretch=2)
    layout_card.addLayout(layout_line2)
    layout_card.addLayout(layout_line3)
 
    return layout_card
 
layout_card = create_layout()
 
 
def next_question():
    window.cur_question += 1
    if window.cur_question >= len(questions_List):
        window.cur_question = 0
    question = questions_List[window.cur_question]
    shuffle(answers)
    answers[0].setText(question.correct_answer)
    answers[1].setText(question.incorrect_answer1)
    answers[2].setText(question.incorrect_answer2)
    answers[3].setText(question.incorrect_answer3)
    lb_Question.setText(question.question)
    lb_Correct.setText(question.correct_answer)
    RadioGroupBox.show()
    AnswersGroup.hide()
    btn_ok.setText('Answer')
    RadioGroup.setExclusive(False)
    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)
    RadioGroup.setExclusive(True)
 
def check_answer():
    if answers[0].isChecked():
        lb_result.setText("Correct!")
    else:
        lb_result.setText("Incorrect")
    RadioGroupBox.hide()
    AnswersGroup.show()
    btn_ok.setText('Next Question')
 
 
def click_ok():
    if btn_ok.text() == 'Answer':
        check_answer()
    else:
        next_question()
 
 
# Add result panel to Layout
 
window = QWidget()
window.setLayout(layout_card)
window.setWindowTitle('Memo Card')
window.cur_question = -1
btn_ok.clicked.connect(click_ok)
next_question()
window.resize(400, 300)
window.show()
app.exec()