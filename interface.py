import time

from rich.table import Table

import models
from classes import Circuit, Team
from development import upgrade_car


def print_positions(teams, console):

    team_standings, driver_standings = models.championship(teams)

    table_1 = Table(title="Drivers Championship", title_style="cyan")

    table_2 = Table(title="Constructors Championship", title_style="red")

    table_1.add_column("Position", justify="center")
    table_1.add_column("Driver")
    table_1.add_column("Points", justify="right")

    table_2.add_column("Position", justify="center")
    table_2.add_column("Team")
    table_2.add_column("Points", justify="right")

    for position, (name, points) in enumerate(driver_standings, start=1):
        table_1.add_row(str(position), name, str(points))

    for position, (name, points) in enumerate(team_standings, start=1):
        table_2.add_row(str(position), name, str(points))

    console.print(table_1)
    console.print(table_2)

    time.sleep(5) 


def print_menu(current_round, current_season, calendar, console,selected_team:Team):
    x = calendar[current_round]
    console.print("F-ONE MANAGER")
    console.print("Budget:",selected_team.budget)
    console.print("Current team:",selected_team.name)
    console.print("Season:", current_season)
    console.print("Round:", current_round + 1 , "/", len(calendar))
    console.print("Next round:", x.name)
    console.print("1. Next race")
    console.print("2. Championship Standings")
    console.print("3. Calendar")
    console.print("4. Upgrades")
    console.print("5. Exit")


def print_calendar(calendar, console, current_round):

    table_1 = Table(title="Calendar", title_style="cyan")

    table_1.add_column("Track name", justify="center")
    table_1.add_column("Laps")

    for i in range(len(calendar)):
        if current_round == i:
            calendar2: Circuit = calendar[i]
            table_1.add_row(calendar2.name, str(calendar2.laps), style="blue underline")
        else:
            calendar1: Circuit = calendar[i]
            table_1.add_row(calendar1.name, str(calendar1.laps))

    console.print(table_1)

    time.sleep(5)

def print_race_results(standings, console):
    table = Table(title="Race Results", title_style="cyan")

    table.add_column("POS", justify="center")
    table.add_column("Driver")
    table.add_column("Time", justify="right")
    table.add_column("Gap", justify="right")

    leader_time = standings[0][1]

    for position, (name, time1) in enumerate(standings, start=1):
        gap = time1 - leader_time

        table.add_row(
            str(position),
            name,
            f"{time1:.3f}s",
            "LEADER" if position == 1 else f"+{gap:.3f}s"
        )

    console.print(table)

def print_start_menu(console):
    
    console.print("SELECT YOUR TEAM")
    console.print("")
    console.print("1. Aston Martin")
    console.print("2. Ferrari")
    console.print("3. Williams")
    console.print("4. Mercedes")
    console.print("5. Red Bull")

def print_upgrades(team:Team,console):
    console.print("Choose the new upgrade for 100K")
    console.print("")
    console.print("aerodynamics:", team.team_car.aerodynamics)
    console.print("chassis:", team.team_car.chassis)
    console.print("engine:", team.team_car.engine)
    console.print("reliability:", team.team_car.reliability)

    option = str(input("> "))
    if option == "aerodynamics" or option == "chassis" or option == "engine" or option == "reliability":
        team = upgrade_car(team,option,console)
    return team
    