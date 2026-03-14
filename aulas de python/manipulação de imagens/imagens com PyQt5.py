import os
from PIL import Image
from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QVBoxLayout, QGroupBox, QRadioButton, QPushButton, QLabel, QListWidget, QTextEdit, QInputDialog, QFileDialog

#editor do chaleira

app = QApplication([])
win = QWidget()
win.setWindowTitle("chaleiras")
win.resize(1980,1080)

def start():
    #criar buttons e labels

    file = QPushButton("Folder")
    left = QPushButton("Left")
    right = QPushButton("Right")
    b_and_w = QPushButton("BLACK")
    sharpness = QPushButton("Sharpness")
    mirror = QPushButton("Mirror")
    list = QListWidget()
    image = QLabel("Image")

    #criar layouts

    coluna_1 = QVBoxLayout()
    coluna_2 = QVBoxLayout()
    layout_1 = QHBoxLayout()
    layout_2 = QHBoxLayout()
    coluna_1.addWidget(file)
    coluna_1.addWidget(list)
    coluna_2.addWidget(image, 95)
    layout_2.addWidget(left)
    layout_2.addWidget(right)
    layout_2.addWidget(b_and_w)
    layout_2.addWidget(sharpness)
    layout_2.addWidget(mirror)

    coluna_2.addLayout(layout_2)

    layout_1.addLayout(coluna_1, 20)
    layout_1.addLayout(coluna_2, 80)

    win.setLayout(layout_1)

    return app, win, file, left, right, b_and_w, sharpness, mirror, list, image, coluna_1, coluna_2, layout_1, layout_2


app, win, file, left, right, b_and_w, sharpness, mirror, list, image, coluna_1, coluna_2, layout_1, layout_2 = start()

def filter(files, extensions):
    result = []
    for filename in files:
        for ext in extensions:
            if filename.endswith(ext):
                result.append(filename)
    return result

def show_files():
    extensions = ['.jpg','.jpeg','.png''.gif','.bmp']
    workdir = QFileDialog.getExistingDirectory()
    filenames = filter(os.listdir(workdir),extensions)
    list.clear()
    for filename in filenames():
        list.addItem(filename)

file.clicked.connect(show_files)

win.show()

app.exec()







    
