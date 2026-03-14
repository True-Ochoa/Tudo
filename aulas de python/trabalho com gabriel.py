import customtkinter as ctk
import requests
from random import randint

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

window = ctk.CTk()
window.title("Trabalho com o Gabriel")
window.geometry("2390x1250")
window.resizable(width=False, height=False)

textbox = ctk.CTkTextbox(window, width=1000, height=1250)
textbox.place(x = 20, y = 20)

counter = 1

def button_create_note_function():
    #create input
    global counter
    dialog = ctk.CTkInputDialog(text="Type in your note", title="Create Note")
    v = {
        'id' : counter,
        'name' : dialog.get_input(),
        'text' : ""

    }
    url = requests.post('https://6839bdab6561b8d882b18819.mockapi.io/texts', json=v)
    url.json()
    return v
    print(url.status_code)
    counter += 1


v_id = button_create_note_function()



scrollable_frame = ctk.CTkScrollableFrame(window, width=700, height=1200)
scrollable_frame.place(x = 1650, y = 20)


button_create_note = ctk.CTkButton(window, text="Create note", command=button_create_note_function)
button_create_note.place(x = 1200, y = 1220)

def button_scroll_clicked():
    id_real = create_buttons()
    url = requests.get(f'https://6839bdab6561b8d882b18819.mockapi.io/texts/{id_real}')
    data = url.json()
    textbox.delete("1.0", "end")
    textbox.insert("1.0", data['text'])

def create_buttons():
    response = requests.get('https://6839bdab6561b8d882b18819.mockapi.io/texts')
    data = response.json()
    
    for item in data:
        button = ctk.CTkButton(scrollable_frame, text=item['name'], command=lambda id=item['id']: print(f"Button {id} clicked!"))
        button.pack(pady=10)

def save_button_pressed():
    text_to_save = textbox.get("1.0", "end-1c")
    v_2 = {
        'text' : text_to_save

    }
    print(v_id['id'])
    url = requests.patch(f'https://6839bdab6561b8d882b18819.mockapi.io/texts/{v_id["id"]}', json=v_2)
      # Get text from the textbox

button_test = ctk.CTkButton(window, text="Save note", command=save_button_pressed)
button_test.place(x = 1020, y = 1220)

create_buttons()


window.mainloop()