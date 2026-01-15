import tkinter as tk
from tkinter import messagebox

# Ventana de inicio
inicio = tk.Tk()
inicio.title('Inicio')
inicio.geometry('600x400')
inicio.resizable(0, 0)  # Evita cambiar tamaño
inicio.configure(bg = '#000000')

# Función para abrir la calculadora
def abrir_calculadora():
    inicio.destroy()  # Cierra la ventana de inicio
    abrir_ventana_calculadora()  # Abre la calculadora

# Botón para iniciar la calculadora
boton_iniciar = tk.Button(
    inicio, 
    text='Iniciar Calculadora', 
    font=('Orbitron', 30), 
    command=abrir_calculadora,
    bg="#00FFFF",
    bd=5,
    relief='ridge',
    activebackground="#FF8800",
    activeforeground="#000000",
    )
boton_iniciar.pack(expand=True)

#Abrir calculadora
def abrir_ventana_calculadora():
    root = tk.Tk()
    root.title('Calculadora')
    root.geometry('500x600')  # Ajusta tamaño para 5 columnas
    root.resizable(0, 0)  # Evita cambiar tamaño
    root.configure(bg='#000000')

    color_texto = "#00FFFF"
    color_boton = "#000000"
    color_boton_igual = "#00FFFF"
    color_boton_limpiar = "#00FFFF"
    
    screen_text = tk.StringVar() # Variable para mostrar texto en pantalla

    # Etiqueta (pantalla) donde se muestra la operación o resultado
    screen_label = tk.Label(
        root,
        textvariable=screen_text,
        font=('Orbitron', 30),
        bg="#000000",
        fg=color_texto,
        anchor='e',  # Alineado a la derecha
        padx=10,
        bd=5,
        relief='ridge'
    )
    screen_label.grid(row=0, column=0, columnspan=5, sticky='we', pady=10)  # Abarca 5 columnas
    
    # Expresión matemática actual
    expression = ''

    # Función para agregar caracteres a la expresión
    def press(num):
        nonlocal expression
        expression += str(num)
        screen_text.set(expression)

    # Función para evaluar la expresión
    def equalpress():
        try:
            nonlocal expression
            result = str(eval(expression))  # Evalúa la expresión
            screen_text.set(result)  # Muestra resultado
            expression = result  # Actualiza expresión
        except Exception:
            messagebox.showerror("Error", "Entrada no válida")  # Muestra error
            screen_text.set('')  # Limpia pantalla
            expression = ''  # Limpia expresión


    # Función para limpiar pantalla y expresión
    def limpiar():
        nonlocal expression
        screen_text.set('')
        expression = ''

    # Lista de botones (texto, fila, columna)
    buttons = [
        ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('(', 1, 3), (')', 1, 4),
        ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('+', 2, 3), ('-', 2, 4),
        ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('*', 3, 3), ('%', 3, 4),
        ('0', 4, 0), ('.', 4, 1), ('/', 4, 2)
    ]

    # Crear cada botón numérico y de operación
    for (text, row, col) in buttons:
        button = tk.Button(
            root,
            text=text,
            width=5,
            height=2,
            font=('Orbitron', 18),
            bg=color_boton,
            fg=color_texto,
            command=lambda t=text: press(t),
            bd=5,
            relief='ridge'
        )
        button.grid(row=row, column=col, padx=5, pady=5, sticky='nsew')

    # Botón igual
    equal_button = tk.Button(
        root,
        text='=',
        width=5,
        height=2,
        font=('Orbitron', 18),
        bg=color_boton_igual,
        fg="#000000",
        command=equalpress,
        bd=5,
        relief='ridge'
    )
    equal_button.grid(row=5, column=0, columnspan=5, padx=5, pady=5, sticky='nsew')

    # Botón limpiar (C)
    limpiar_button = tk.Button(
        root,
        text='C',
        width=5,
        height=2,
        font=('Orbitron', 18),
        bg=color_boton_limpiar,
        fg="#000000",
        activebackground="#FF8800", #Cambia de color el fondito :)
        activeforeground="#000000",
        command=limpiar,
        bd=5,
        relief='ridge'
    )
    limpiar_button.grid(row=4, column=3, columnspan=5, padx=2, pady=5, sticky='nsew')

    # Configurar filas para que se expandan proporcionalmente
    for i in range(6):  # 0 pantalla + 5 filas de botones
        root.grid_rowconfigure(i, weight=1)

    # Configurar columnas para que se expandan proporcionalmente
    for i in range(5):  # 5 columnas
        root.grid_columnconfigure(i, weight=1)

    # Iniciar loop principal de la calculadora
    root.mainloop()

inicio.mainloop()

#Gracias por probar el programa. Atte. Lourdes :)