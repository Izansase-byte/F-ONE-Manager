import random

import classes
from data import Team
import development


def lap_sim(team: classes.Team, track: classes.Circuit):
    car_capacity = (
        team.team_car.aerodynamics + team.team_car.chassis + team.team_car.engine
    ) / 3

    time_1 = (
        track.base_lap_time - car_capacity - team.driver_1.skill + random.gauss(0, 0.3)
    )

    time_2 = (
        track.base_lap_time - car_capacity - team.driver_2.skill + random.gauss(0, 0.3)
    )

    return ([team.driver_1.name, time_1], [team.driver_2.name, time_2])


def race_sim(teams: list[classes.Team], track: classes.Circuit, x=None):
    if x is not None:
        random.seed(x)

    total_lap_times = []
    result = {}

    for team in teams:
        result[team.driver_1.name] = 0.0
        result[team.driver_2.name] = 0.0

    for lap_number in range(track.laps):
        lap_times = []

        for team in teams:
            team_lap = lap_sim(team, track)
            lap_times.append(team_lap)

            for name, time in team_lap:
                result[name] += time

        total_lap_times.append([lap_number + 1, lap_times])

    final_result = sorted(result.items(), key=lambda driver: driver[1])

    return total_lap_times, final_result


def championship(teams: list[classes.Team]):
    driver_championship = {}
    team_championship = {}

    for team in teams:
        team.points = team.driver_1.points + team.driver_2.points

        driver_championship[team.driver_1.name] = team.driver_1.points
        driver_championship[team.driver_2.name] = team.driver_2.points

        team_championship[team.name] = team.points

    driver_championship = sorted(
        driver_championship.items(), key=lambda driver: driver[1], reverse=True
    )

    team_championship = sorted(
        team_championship.items(), key=lambda team: team[1], reverse=True
    )

    return team_championship, driver_championship


def assign_points(teams: list[classes.Team], standings: list):
    POINTS = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1]

    drivers = {}

    for team in teams:
        drivers[team.driver_1.name] = team.driver_1
        drivers[team.driver_2.name] = team.driver_2
    
    for position, (name, time) in enumerate(standings[:10]):
        drivers[name].points += POINTS[position]

    return drivers
    
def upgrade_car(team: Team, component: str, console):
        components = ["engine", "aerodynamics", "chassis", "reliability"]
    
        if component not in components:
            console.print("Invalid component")
            return team
    
        current_value = getattr(team.team_car, component)
    
        if team.budget < 100000 or current_value >= 1.0:
            console.print("Upgrade couldn't be made")
            return team
    
        new_value = min(
            1.0,
            current_value + random.uniform(0, 0.1)
        )
    
        setattr(team.team_car, component, new_value)
    
        team.budget -= 100000
    
        return team


def rival_upgrade_track(teams:list[Team],console):
    for i in range(len(teams)):
        team = teams[i]
        if team.budget <= 400000:
            x = random.randint(1,4)
            if x == 1:
                x = "aerodynamics"
            if x == 2:
                x = "chassis"
            if x == 3:
                x = "engine"
            if x == 4:
                x = "reliability"
            team = development.upgrade_car(team,str(x),console)
        teams[i] = team
    return teams
            