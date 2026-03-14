from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QVBoxLayout, QGroupBox, QRadioButton, QPushButton, QLabel, QListWidget, QTextEdit, QInputDialog

'''class Aluno:
    def __init__(self, name, mark):
        self.name = name
        self.mark = mark

alunos = []

with open('aula.txt', 'r') as file:
    for line in file:
        data = line.split(" ")
        aluno = Aluno(data[0], int(data[1]))
        alunos.append(aluno)

for aluno in alunos:
    print(aluno.name , "-", aluno.mark)

print("Top level:")
for aluno in alunos:
    if aluno.mark > 10:
        print(aluno.name)

average = 0
for aluno in alunos:
    for i in range(len(alunos)):
        average += aluno.mark
    print("the average of the class is", average / len(alunos))
    break'''

import json

with open("notes.json", "r") as file:
    notas = json.load(file)

def start_program():
    app = QApplication([])

    notes_window = QWidget()
    notes_window.setWindowTitle("Linux is way better")
    notes_window.resize(900,600)

    list_notes = QListWidget()
    list_notes_label = QLabel("list of notes")

    button_note_create = QPushButton("create list")
    button_note_delete = QPushButton("apagar a nota")
    button_note_save = QPushButton("guardar a nota")

    field_text = QTextEdit()

    layout_notes = QHBoxLayout()
    
    #primeira coluna

    column = QVBoxLayout()
    column.addWidget(field_text)

    #segunda coluna

    column_2 = QVBoxLayout()
    column_2.addWidget(list_notes_label)
    column_2.addWidget(list_notes)

    #criar 1ª linha da segunda coluna

    row1 = QHBoxLayout()
    row1.addWidget(button_note_create)
    row1.addWidget(button_note_delete)
    column_2.addLayout(row1)

    #criar 2ª linha da segunda coluna

    row2 = QHBoxLayout()
    row2.addWidget(button_note_save)
    column_2.addLayout(row2)

    #colocar na window normal

    layout_notes.addLayout(column, stretch=2)
    layout_notes.addLayout(column_2, stretch=1)

    notes_window.setLayout(layout_notes)

    return app, notes_window, list_notes, field_text, button_note_create, button_note_delete, button_note_save

app, notes_window, list_notes, field_text, button_note_create, button_note_delete, button_note_save = start_program()

notes_window.show()

list_notes.addItems(notas)

def mostrar_notas():
    key = list_notes.selectedItems()[0].text()
    field_text.setText(notas[key]["text"])

def add_notes():
    nome_nota, ok = QInputDialog.getText(notes_window, "Adicionar a nota", "nome da nota: ")
    notas[nome_nota] = {'text': ''}
    list_notes.addItem(nome_nota)

def save_in_file():
    with open("notes.json", "w") as file:
        json.dump(notas, file, sort_keys=True, ensure_ascii=False)


def delete_notes():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        del notas[key]
        list_notes.clear()
        field_text.clear()
        list_notes.addItems(notas)
        save_in_file()

def guardar_notas():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        notas[key]["text"] = field_text.toPlainText()
        save_in_file()


list_notes.itemClicked.connect(mostrar_notas)
button_note_create.clicked.connect(add_notes)
button_note_save.clicked.connect(guardar_notas)
button_note_delete.clicked.connect(delete_notes)

app.exec_()

with open("notes.json", "r") as file:
    notas = json.load(file)

print(notas)
    