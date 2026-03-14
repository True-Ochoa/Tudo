class Button():
    def __init__(self, x, y, text):
        self.x = x
        self.y = y
        self.text = text
        self.appearence = True
    def hide(self):
        self.appearence = False
    def print_info(self):
        print('x cordinate:', self.x ,' \n y cordinate:', self.y ,'\n text:', self.text)

chaleira_quente = Button(100, 100, 'O professor chaleira foi uma lenda da programação, do linux e da matemática. Nascido no primeiro ano de python com 30 e tal anos, foi muito amigo do manuel e do rafael, assustando o bernardo, fazendo-o abandonar isto tudo. Ele é carecterizado pelo seu apelido: Chaleira, pela preferência por café normal, sendo que café cheio é muito diluido e o ódio pelos russos que metem spyware na chamada e o nosso amor pela diana. Estima-se que os horarios foram mudados 473 vezes, e que o bernardo foi a 3 aulas. Desde o inicio que o prof chaleira usava linux, e converteu o manuel em utilizador de linux como se convertia judeus em cristaos antigamente. Desde aí o manuel tem usado linux profissionalmente, usando e aprendendo tudo sobre Arch linux')

chaleira_quente.print_info()