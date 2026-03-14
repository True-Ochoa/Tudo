import time
import os

os.system('clear')

# Um jogo tipo "Monkey type" em que o objetivo é treinar a velocidade de escrita num computador
game = input("Welcome to monkey_type from wish! are you ready to start typing? Your objective is to type the message I'm going to show you as fast as you can! Type 'ready' to start.\n").lower()

counter = 0

counter_2 = 0

error = False

def detect_error(i):
    global error, counter_2
    if counter_2 == 0:
        os.system("clear")
        print("the text you needed to write was:", text, "\n")
        print("the text you wrote was:", written_text, "\n")
        counter_2 += 1
    if written_text_list[i] != text_list[i]:
        print("You have errors! some of those are:\n", )
        error = True
        # printamos as palavras em que tivemos erros e mostramos a sua correção
        error = written_text_list[i]
        written_text_list[i] = "\033[31m" + error + "\033[0m"
        error = "\033[31m" + error + "\033[0m"
        text_word = text_list[i]
        print("\nThe word " + error + " is wrong. The correction is -->\033[32m", text_word, "\033[0m")
    

# inicio do jogo com a confirmação do player
if game == "ready":
    os.system('clear')

    # fazemos o input e contamos o tempo
    text = "teste do programa"
    time_beggining = time.time()
    written_text = input("Your text is:" + text + "\nYour text: ")
    time_end = time.time()
    time_elapsed = time_end - time_beggining

    # convertemos o texto e o input do player para palavras sozinhas para possibilitar a sua comparação (entre o input do player e o texto-objetivo)
    text_list = text.split(' ')
    written_text_list = written_text.split(" ")

    for i in range(len(written_text_list)):
        detect_error(i)
        if len(written_text_list) < len(text_list) and counter == 0:
            print(len(text_list) - len(written_text_list) ,"words are missing!")
            counter += 1
        if error == False and i + 1 == len(text_list):
            # se o utilizador não tiver erros damos-lhe os parabéns (usado outra vez o counter para evitar a repetição do pint)
            print("Wow, you didn't make any mistakes, very nice!")
    print("You took", round(time_elapsed, 2), "seconds to finish")