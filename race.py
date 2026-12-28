import models
from classes import Circuit
from economics import race_eco


def run_race(teams, circuit: Circuit, calendar):
    laps, standings = models.race_sim(teams, circuit)

    teams = race_eco(teams,calendar,standings)
    

    models.assign_points(teams, standings)

    return laps, standings, teams


