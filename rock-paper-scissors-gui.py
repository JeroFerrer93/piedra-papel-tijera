import tkinter as tk
import random

# --- lógica del juego ---
def determinar_ganador(player, computer):
    if player == computer:
        return "Empate"
    elif (
        (player == 'Piedra' and computer == 'Tijeras') or
        (player == 'Papel' and computer == 'Piedra') or
        (player == 'Tijeras' and computer == 'Papel')
    ):
        return "¡Ganaste!"
    else:
        return "La computadora gana"

def jugar(eleccion):
    global player_score, computer_score
    if player_score >= 3 or computer_score >= 3:
        return  # evitar jugadas después de que el juego terminó

    computer = random.choice(['Piedra', 'Papel', 'Tijeras'])
    resultado = determinar_ganador(eleccion, computer)
    etiqueta_computadora.config(text=f"La computadora eligió: {computer}")
    if resultado == "¡Ganaste!":
        player_score += 1
        etiqueta_resultado.config(text="¡Ganaste esta ronda!")
    elif resultado == "La computadora gana":
        computer_score += 1
        etiqueta_resultado.config(text="La computadora gana esta ronda")
    else:
        etiqueta_resultado.config(text="Empate")

    etiqueta_puntaje.config(text=f"Tú: {player_score}  |  Computadora: {computer_score}")

    # comprobar si alguien alcanzó 3 victorias
    if player_score >= 3 or computer_score >= 3:
        if player_score >= 3:
            etiqueta_resultado.config(text="¡Ganaste el juego! 🎉")
        else:
            etiqueta_resultado.config(text="La computadora ganó el juego")
        set_buttons_state("disabled")
        boton_reiniciar.config(state="normal")

def reset_game():
    global player_score, computer_score
    player_score = 0
    computer_score = 0
    etiqueta_puntaje.config(text="Tú: 0  |  Computadora: 0")
    etiqueta_computadora.config(text="")
    etiqueta_resultado.config(text="")
    boton_reiniciar.config(state="disabled")
    set_buttons_state("normal")

def salir():
    ventana.destroy()

def set_buttons_state(state: str):
    for b in opcion_botones:
        b.config(state=state)

# --- interfaz gráfica ---
ventana = tk.Tk()
ventana.title("Piedra, Papel o Tijeras")
ventana.geometry("400x300")

player_score = 0
computer_score = 0

etiqueta_titulo = tk.Label(ventana, text="Piedra, Papel o Tijeras", font=("Arial", 16, "bold"))
etiqueta_titulo.pack(pady=10)

etiqueta_instruccion = tk.Label(ventana, text="El primero en llegar a 3 victorias gana. Elige tu jugada:", font=("Arial", 11))
etiqueta_instruccion.pack(pady=5)

frame_botones = tk.Frame(ventana)
frame_botones.pack()

# almacenar botones para poder activarlos/desactivarlos
opcion_botones = []
for opcion in ['Piedra', 'Papel', 'Tijeras']:
    btn = tk.Button(frame_botones, text=opcion, width=10, font=("Arial", 12),
                    command=lambda o=opcion: jugar(o))
    btn.pack(side=tk.LEFT, padx=5)
    opcion_botones.append(btn)

etiqueta_computadora = tk.Label(ventana, text="", font=("Arial", 12))
etiqueta_computadora.pack(pady=10)

etiqueta_resultado = tk.Label(ventana, text="", font=("Arial", 12, "bold"))
etiqueta_resultado.pack(pady=5)

etiqueta_puntaje = tk.Label(ventana, text="Tú: 0  |  Computadora: 0", font=("Arial", 12))
etiqueta_puntaje.pack(pady=10)

# frame para botones de acción
frame_acciones = tk.Frame(ventana)
frame_acciones.pack(pady=5)

boton_reiniciar = tk.Button(frame_acciones, text="Jugar de nuevo", command=reset_game, font=("Arial", 12))
boton_reiniciar.config(state="disabled")
boton_reiniciar.pack(side=tk.LEFT, padx=8)

tk.Button(frame_acciones, text="Salir", command=salir, font=("Arial", 12)).pack(side=tk.LEFT, padx=8)

ventana.mainloop()