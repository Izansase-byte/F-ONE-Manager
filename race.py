import models
from classes import Circuit, Team


def run_race(teams, circuit: Circuit):
    laps, standings = models.race_sim(teams, circuit)

    models.assign_points(teams, standings)

    return laps, standings
