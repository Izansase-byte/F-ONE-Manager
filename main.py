from rich.console import Console

import data
import interface
import models
from classes import Circuit

current_round = 0
season = 1

console = Console()

calendar = [
    Circuit("Bahrain", 70, 87.5),
    Circuit("Montmelo", 57, 70),
    Circuit("Monaco", 90, 110),
    Circuit("Arabia Saudi", 62, 100.34),
]

names = []
drivers1 = []
drivers2 = []

teams = data.create_teams(names, drivers1, drivers2)

while True:
    interface.print_menu(current_round, season, calendar, console)

    option = input("> ")

    match option:
        case "1":
            models.race_sim(teams,calendar[current_round])
