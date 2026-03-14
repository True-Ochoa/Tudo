import customtkinter as ctk
import requests

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

window = ctk.CTk()
window.title("Trabalho final ctk com API")
window.geometry("1400x800")
window.resizable(width=False, height=False)

textbox = ctk.CTkTextbox(window, width=600, height=700)
textbox.place(x=20, y=20)
textbox.configure(state="disabled")  # Inicialmente readonly

scrollable_frame = ctk.CTkScrollableFrame(window, width=400, height=700)
scrollable_frame.place(x=950, y=20)

selected_note_id = None
checkbox_refs = []

# Selecionar uma nota
def on_checkbox_selected(note_id, checkbox):
    global selected_note_id

    # Deselecionar os outros checkboxes
    for cb in checkbox_refs:
        if cb != checkbox:
            cb.deselect()

    selected_note_id = note_id
    checkbox.select()

    # Buscar e mostrar a nota
    res = requests.get(f'https://6839bdab6561b8d882b18819.mockapi.io/texts/{note_id}')
    if res.status_code == 200:
        note = res.json()
        textbox.configure(state="normal")
        textbox.delete("1.0", "end")
        textbox.insert("1.0", note['text'])
        textbox.configure(state="disabled")

# Criar nova pessoa
def button_create_person():
    global selected_note_id
    dialog = ctk.CTkInputDialog(text="Type in your note", title="Create Note")
    v = {
        'id' : selected_note_id,
        'name' : dialog.get_input(),
        'text' : ""

    }
    url = requests.post('https://6839bdab6561b8d882b18819.mockapi.io/texts', json=v)
    url.json()
    print(url.status_code)
    create_list()   # Atualizar a lista de pessoas

# Adicionar nota à pessoa selecionada
def button_add_note():
    global selected_note_id
    new_note = ctk.CTkInputDialog(text="Type in your note", title="Add Note")
    note_text = new_note.get_input()
    v = {
        'id': selected_note_id,
        'text': note_text
    }
    url = requests.patch(f'https://6839bdab6561b8d882b18819.mockapi.io/texts/{selected_note_id}', json=v)
    print(url.status_code)
    create_list() # Atualizar a lista de pessoas


# Eliminar a nota
def delete_note():
    url = requests.delete(f'https://6839bdab6561b8d882b18819.mockapi.io/texts/{selected_note_id}')
    print(url.status_code)
    create_list()  # Atualizar a lista de pessoas


# Criar lista de pessoas com checkboxes
def create_list():
    global checkbox_refs, selected_note_id
    for widget in scrollable_frame.winfo_children():
        widget.destroy()

    checkbox_refs = []
    selected_note_id = None

    response = requests.get('https://6839bdab6561b8d882b18819.mockapi.io/texts')
    data = response.json()

    for item in data:
        checkbox = ctk.CTkCheckBox(
            scrollable_frame,
            text=item['name'],
            command=lambda id=item['id'], cb=None: on_checkbox_selected(id, cb)
        )
        checkbox.pack(anchor="w", pady=5, padx=10)
        checkbox_refs.append(checkbox)
        checkbox.configure(command=lambda id=item['id'], cb=checkbox: on_checkbox_selected(id, cb))

def delete_all():
    global checkbox_refs
    # Eliminar todas as notas
    for i in range(len(checkbox_refs)):
        url = requests.delete(f'https://6839bdab6561b8d882b18819.mockapi.io/texts/{i + 1}')
        create_list()  # Atualizar a lista de pessoas
        print(url.status_code)


# Botões
button_create = ctk.CTkButton(window, text="Criar Pessoa (direita)", command=button_create_person)
button_create.place(x=650, y=740)

button_add = ctk.CTkButton(window, text="Adicionar Nota (esquerda)", command=button_add_note)
button_add.place(x=450, y=740)

button_delete = ctk.CTkButton(window, text="Eliminar Nota", command=delete_note, fg_color="red")
button_delete.place(x=260, y=740)

button_refresh = ctk.CTkButton(window, text="Atualizar Lista", command=create_list)
button_refresh.place(x=20, y=740)

button_delete_all = ctk.CTkButton(window, text="Eliminar Todas as Notas", command=delete_all, fg_color="red")
button_delete_all.place(x=900, y=740)

create_list()
window.mainloop()