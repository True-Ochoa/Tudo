import os
from PIL import Image
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QListWidget, QHBoxLayout,
    QLabel, QFileDialog
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
 
 
app = QApplication([])
win = QWidget()
win.resize(700,500)
win.setWindowTitle('')
 
def window():
    #widgets col1
    btn_directory = QPushButton("Folder")
    list_files = QListWidget()
   
    #widgets col2
    lbl_image = QLabel("Image")
    btn_left = QPushButton("Left")
    btn_right = QPushButton("Right")
    btn_flip = QPushButton("Mirror")
    btn_sharp = QPushButton("Sharpness")
    btn_bw = QPushButton("B/W")
   
    col1 = QVBoxLayout()
    col2 = QVBoxLayout()
    layout_1 = QHBoxLayout()
    layout_2 = QHBoxLayout()
 
    col1.addWidget(btn_directory)
    col1.addWidget(list_files)
    layout_1.addLayout(col1,20)
    layout_1.addLayout(col2,80)
   
    col2.addWidget(lbl_image,95)
    layout_2.addWidget(btn_left)
    layout_2.addWidget(btn_right)
    layout_2.addWidget(btn_flip)
    layout_2.addWidget(btn_sharp)
    layout_2.addWidget(btn_bw)
    col2.addLayout(layout_2)
 
    win.setLayout(layout_1)
   
    return btn_right, btn_left, list_files, lbl_image, btn_directory, list_files
 
 
btn_right, btn_left, list_files, lbl_image, btn_directory, list_files = window()
 
def filter(files, extensions):
    result = []
    for filename in files:
        for ext in extensions:
            if filename.endswith(ext):
                result.append(filename)
    return result
 
def mostraListaFicheiros():
    global workdir
    extensions = ['.jpg', '.jpeg','.png','.gif','.bmp']
    workdir = QFileDialog.getExistingDirectory()
    filenames = filter(os.listdir(workdir),extensions)
    list_files.clear()
    for filename in filenames:
        list_files.addItem(filename)
   
 
class ImageProcessor:
    image = None
    dir = None
    filename = None
    save_dir = "Modified/"
    
    def loadImage(self, dir, filename):
        self.dir = dir
        self.filename = filename
        self.image = Image.open(os.path.join(dir,filename))
       
    def showImage(self,path):
        pixmapimage = QPixmap(path)
        w, h = lbl_image.width(), lbl_image.height()
        pixmapimage = pixmapimage.scaled(w,h, Qt.KeepAspectRatio)
        lbl_image.setPixmap(pixmapimage)

    def saveImage(self):
        path = os.path.join(workdir,self.save_dir)
        if not(os.path.exists(path) or os.path.isdir(path)):
            os.mkdir(path)
        fullname = os.path.join(path, self.filename)
        self.image.save(fullname)
       
    def rodar_esquerda(self):
        self.image = self.image.transpose(Image.ROTATE_90)
        self.saveImage()
        self.showImage(os.path.join(workdir,self.save_dir, self.filename))

    def rodar_direita(self):
        self.image = self.image.transpose(Image.ROTATE_270)
        self.saveImage()
        self.showImage(os.path.join(workdir,self.save_dir, self.filename))
       
workimage = ImageProcessor()
 
def mostrarImagemSelecionada():
    if list_files.currentRow() >= 0:
        filename = list_files.currentItem().text()
        workimage.loadImage(workdir, filename)
        image_path = os.path.join(workimage.dir, workimage.filename)
        workimage.showImage(image_path)


btn_directory.clicked.connect(mostraListaFicheiros)
list_files.currentRowChanged.connect(mostrarImagemSelecionada)
btn_left.clicked.connect(workimage.rodar_esquerda)
btn_right.clicked.connect(workimage.rodar_direita)


win.show()
 
app.exec()