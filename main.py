import random
import time

from rich.console import Console

import data
import interface
import race
from classes import Circuit, Driver
from models import championship, rival_upgrade_track

current_round = 0
season = 1
last_season = 1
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
winner = 0
winner_driver = 0
winner1 = 0
winner_driver1 = 0
winner_driver2 = 0

while True:
    if season != last_season:
        for i in range(len(teams)):
            team = teams[i]
            team_points = int(team.points)

            if winner <= team.points:
                winner = team.points
                winner1 = team
            if winner_driver <= team.driver_1.points:
                winner_driver = team.driver_1.points
                winner_driver1 = team
                winner_driver2 = team.driver_1
            if winner_driver <= team.driver_2.points:
                winner_driver = team.driver_2.points
                winner_driver1 = team
                winner_driver2 = team.driver_2

            team.points = 0
            team.driver_1.points = 0
            team.driver_2.points = 0

            for i in range(len(teams)):
                if winner1 == teams[i]:
                    teams[i].budget += 500000
                if winner_driver1 == teams[i] or winner_driver1 == teams[i]:
                    teams[i].budget += 500000

        last_season += 1

        console.print("This year winner team is", winner1.name)
        console.print("")
        console.print("This year winning driver is", winner_driver2.name)

        time.sleep(5)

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
                laps, standings, teams = race.run_race(
                    teams, calendar[current_round], calendar
                )
                current_round += 1

            if current_round == len(calendar):
                console.print("Season completed!")

                current_round = 0
                season += 1
            teams = rival_upgrade_track(teams, console, selected_team)

        case "2":
            interface.print_positions(teams, console)

        case "3":
            interface.print_calendar(calendar, console, current_round)

        case "4":
            selected_team = interface.print_upgrades(selected_team, console)
        case "5":
            break

    