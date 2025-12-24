import random
from rich.console import Console
from rich.prompt import IntPrompt

console = Console()
prompt = IntPrompt()

num = random.randint(1, 99)
tries = 0

console.print("\n[bold]========== Number Guessing Game ==========[/bold]")
while True:
    try:
        usr_num = prompt.ask("[cyan]Enter your guess: [/cyan]")
        
        if usr_num < num:
            tries+=1
            console.print("[red][bold]It's higher[/bold], try again![/red]")
        elif usr_num > num:
            tries+=1
            console.print("[red][bold]It's lower[/bold], try again![/red]")
        elif usr_num == num:
            console.print(f"[green][bold]You Win![/bold] The number was {num}, You guessed the number in [bold]{tries}[/bold] tries.[/green]")
            break
    except ValueError:
        tries+=1
        console.print("[bold red]Input must be a number![/bold red]")