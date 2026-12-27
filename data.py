from classes import Car, Circuit, Team


def create_teams(names, drivers1, drivers2):
    teams = []
    for i in range(len(names)):
        teams.append(create_team(names[i], drivers1[i], drivers2[i]))
    return teams


def create_team(name, driver1, driver2):
    car = Car(50, 50, 50, 50)
    team = Team(name, 500000, driver1, driver2, car)

    return team


def update_team(teams, objective_team, budget=0, driver1=0, driver2=0, car=0):
    if budget != 0:
        for i in range(len(teams)):
            if teams[i][0] == objective_team:
                teams[i][1] = budget
    if driver1 != 0:
        for i in range(len(teams)):
            if teams[i][0] == objective_team:
                teams[i][2] = driver1
    if driver2 != 0:
        for i in range(len(teams)):
            if teams[i][0] == objective_team:
                teams[i][3] = driver2
    if car != 0:
        for i in range(len(teams)):
            if teams[i][0] == objective_team:
                teams[i][4] = car

    return teams


def update_calendar(calendar, track: Circuit):
    calendar.append(track)

    return calendar
