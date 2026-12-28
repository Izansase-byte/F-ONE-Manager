import random

from classes import Team


def upgrade_car(team: Team, component: str,console):
    if team.budget >= 100000 and team.team_car.aerodynamics >= 1.0 or team.team_car.chassis >= 1.0 or team.team_car.engine >= 1.0 or team.team_car.reliability >= 1.0:
        if component == "aerodynamics":
            team.budget -= 100000
            team.team_car.aerodynamics += random.uniform(0, 0.1)
        if component == "chassis":
            team.budget -= 100000
            team.team_car.chassis += random.uniform(0,0.1)
        if component == "engine":
            team.budget -= 100000
            team.team_car.engine += random.uniform(0,0.1)
        if component == "reliabilty":
            team.budget -= 100000
            team.team_car.reliability += random.uniform(0,0.1)
    else: 
        console.print("Upgrade couldn't be made")
    
    return team