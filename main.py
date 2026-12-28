import random

from rich.console import Console

import data
import interface
from models import rival_upgrade_track
import race
from classes import Circuit, Driver

current_round = 0
season = 1
selected_team = 0

console = Console()

calendar = [
    Circuit("Bahrain", 70, 87.5),
    Circuit("Montmelo", 57, 70),
    Circuit("Monaco", 90, 110),
    Circuit("Arabia Saudi", 62, 100.34),
]

names = ["Aston Martin", "Ferrari", "Williams", "Mercedes", "Red Bull"]
drivers1 = [
    "Fernando Alonso",
    "Lewis Hamilton",
    "Carlos Sainz",
    "Kimi Antonelli",
    "Max Verstappen",
]
drivers2 = [
    "Lance Stroll",
    "Charles Leclerc",
    "Kevin Bread",
    "George Rusell",
    "Checo Perez",
]

drivers_1 = []
drivers_2 = []
r = 0

for i in range(len(drivers1)):
    drivers_1.append(
        Driver(
            drivers1[i],
            random.uniform(0, 1.0),
            random.uniform(0, 1.0),
            random.randint(100000, 250000),
        )
    )
    drivers_2.append(
        Driver(
            drivers2[i],
            random.uniform(0, 1.0),
            random.uniform(0, 1.0),
            random.randint(100000, 5000000),
        )
    )

teams = data.create_teams(names, drivers_1, drivers_2)


while True:

    if selected_team == 0:

        interface.print_start_menu(console)

        option = input("> ")

        r = int(option)
        
        selected_team = teams[int(option) - 1]
    
    interface.print_menu(current_round, season, calendar, console, selected_team)

    option = input("> ")

    match option:
        case "1":
            if current_round < len(calendar):
                laps, standings,teams = race.run_race(teams, calendar[current_round],calendar)
                current_round += 1

            else:
                console.print("Season completed!")

                current_roand = 0
                season += 1
            teams = rival_upgrade_track(teams,console)

        case "2":
            interface.print_positions(teams, console)

        case "3":
            interface.print_calendar(calendar, console,current_round)

        case "4":  
            selected_team = interface.print_upgrades(selected_team,console)
            teams[r] = selected_team
        case "5":
            break

    