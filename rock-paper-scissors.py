"""
Create a Rock Paper Scissors game where the player inputs their choice
and plays  against a computer that randomly selects its move, 
with the game showing who won each round.
Add a score counter that tracks player and computer wins, 
and allow the game to continue until the player types “quit”.
"""

# --- imports ---
import os, platform, random, time
from art import text2art
from playsound import playsound
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table
from rich import box
from rich.theme import Theme
from colorama import init

# --- consola y tema ---
init(autoreset=True)
custom_theme = Theme({
    "info": "dim cyan",
    "warning": "magenta",
    "danger": "bold red"
})
console = Console(theme=custom_theme)

# --- helpers ---
def clear_console():
    os.system('cls' if platform.system() == "Windows" else 'clear')

def display_welcome():
    ascii_art = text2art("Rock Paper Scissors", font="block", chr_ignore=True)
    console.print(
        Panel(ascii_art, title="Welcome to", subtitle="Rock Paper Scissors Game!", style="bold green"),
        justify="center"
    )
    # sonido opcional: no rompas si no existe el mp3
    try:
        playsound('welcome_sound.mp3', block=False)
    except Exception:
        pass
    time.sleep(2)
    clear_console()

def get_player_choice():
    choices = ['rock', 'paper', 'scissors', 'quit']
    while True:
        player_input = Prompt.ask("Enter your choice (rock, paper, scissors) or 'quit' to exit").lower()
        if player_input in choices:
            return player_input
        console.print("Invalid choice. Please try again.", style="danger")

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def determine_winner(player: str, computer: str) -> str:
    if player == computer:
        return "tie"
    elif (
        (player == 'rock'     and computer == 'scissors') or
        (player == 'paper'    and computer == 'rock')     or
        (player == 'scissors' and computer == 'paper')
    ):
        return "player"
    else:
        return "computer"

def display_score(player_score: int, computer_score: int):
    table = Table(title="Scoreboard", box=box.ROUNDED, style="bold blue")
    table.add_column("Player",   justify="center", style="cyan",    no_wrap=True)
    table.add_column("Computer", justify="center", style="magenta", no_wrap=True)
    table.add_row(str(player_score), str(computer_score))
    console.print(table)

def main():
    display_welcome()
    player_score = 0
    computer_score = 0
    while True:
        player_choice = get_player_choice()
        if player_choice == 'quit':
            console.print("Thanks for playing! Goodbye!", style="info")
            break

        computer_choice = get_computer_choice()
        console.print(f"Computer chose: {computer_choice}", style="warning")

        winner = determine_winner(player_choice, computer_choice)
        if winner == "player":
            console.print("You win this round!", style="info")
            player_score += 1
        elif winner == "computer":
            console.print("Computer wins this round!", style="danger")
            computer_score += 1
        else:
            console.print("It's a tie!", style="warning")

        display_score(player_score, computer_score)
        time.sleep(2)
        clear_console()

if __name__ == "__main__":
    main()

    