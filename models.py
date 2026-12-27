import random

import classes


def lap_sim(team: classes.Team, track: classes.Circuit,x = None):
    random.seed(x)
    car_capacity = (team.team_car.aerodynamics + team.team_car.chassis + team.team_car.engine) / 3
    time_1 = track.base_lap_time - car_capacity - team.driver_1.skill + random.gauss(0,0.3)
    time_2 = track.base_lap_time - car_capacity - team.driver_2.skill + random.gauss(0,0.3)
    
    return time_1, time_2
    
def race_sim(teams, track: classes.Circuit,x = None):
    total_lap_times = []
    lap_times = []
    for i in range(track.laps):
        for j in range(len(teams)):
            lap_times = []
            team:classes.Team = teams[j]
            lap_times.append(lap_sim(team,track,x))
        total_lap_times.append([i,lap_times])

    return total_lap_times

def championship(teams):
    driver_championship = {}
    team_championship = {}
    for i in range(len(teams)):
        team:classes.Team = teams[i] 
        team.points = team.driver_1.points + team.driver_2.points
        driver_championship[team.driver_1.name] = team.driver_1.points
        driver_championship[team.driver_2.name] = team.driver_2.points
        team_championship[team.name] = team.points
    driver_championship = sorted(driver_championship, reverse=True)
    team_championship = sorted(team_championship, reverse=True)

    return team_championship,driver_championship
