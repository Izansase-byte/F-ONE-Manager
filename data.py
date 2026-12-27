import random

from classes import Car, Circuit, Team


def create_teams(names, drivers1, drivers2):
    teams = []
    for i in range(len(names)):
        teams.append(create_team(names[i], drivers1[i], drivers2[i]))
    return teams


def create_team(name, driver1, driver2):
    car = Car(random.uniform(0,1.0), random.uniform(0,1.0), random.uniform(0,1.0), random.uniform(0,1.0))
    team = Team(name, 500000, driver1, driver2, car)

    return team


def update_team(
    teams, objective_team, budget=None, driver1=None, driver2=None, car=None
):
    for team in teams:
        if team.name == objective_team:
            if budget is not None:
                team.budget = budget

            if driver1 is not None:
                team.driver_1 = driver1

            if driver2 is not None:
                team.driver_2 = driver2

            if car is not None:
                team.team_car = car

            break

    return teams


def update_calendar(calendar, track: Circuit):
    calendar.append(track)

    return calendar
