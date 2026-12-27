from rich.console import Console

import data
import interface
import models
from classes import Circuit

current_round = 1
season = 1

console = Console()

calendar = [
    Circuit("Bahrain", 70, 87.5),
    Circuit("Montmelo", 57, 70),
    Circuit("Monaco", 90, 110),
    Circuit("Arabia Saudi", 62, 100.34),
]

names = ["Aston Martin","Ferrari","Williams","Mercedes","Red Bull"]
drivers1 = ["Fernando Alonso","Lewis Hamilton","Carlos Sainz","Kimi Antonelli","Max Verstappen"]
drivers2 = ["Lance Stroll","Charles Leclerc","Kevin Bread","George Rusell","Checo Perez"]

teams = data.create_teams(names, drivers1, drivers2)

while True:
    interface.print_menu(current_round, season, calendar, console)

    option = input("> ")

    match option:
        case "1":
            x = models.race_sim(teams,calendar[current_round])
            current_round += 1

        case "2":
            interface.print_positions(teams,console)

        case "3":
            interface.print_calendar(calendar,console)

        case"4":
            break