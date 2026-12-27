import random

from classes import Car, Circuit, Driver, Team
from models import lap_sim, race_sim


def test_lap_sim():
    
    teams = []
    driver1 = Driver("Fernando",0.95,0.90,100000)
    driver2 = Driver("Lance",0.70,0.80,40000)
    car1 = Car(0.70,0.70,0.70,0.70)
    
    team_1 = Team("Aston Martin",500000,driver1,driver2,car1)
    
    driver3 = Driver("Carlos",0.90,0.87,60000)
    driver4 = Driver("Kevin",0.72,0.83,50000)
    car2 = Car(0.60,0.50,0.80,0.70)
    
    team_2 = Team("Williams",250000,driver3,driver4,car2)
    
    teams.append(team_1)
    teams.append(team_2)
    
    track1 = Circuit("Spa",70,87.5)

    x = (lap_sim(teams[0],track1,2))

    random.seed(2)
    
    r = 87.5 - 0.95 - 0.7 + random.gauss(0,0.3)

    print(len(x))
    
    assert len(x) == 2
    assert x[0] == r

def test_race_sim():
    teams = []
    driver1 = Driver("Fernando",0.95,0.90,100000)
    driver2 = Driver("Lance",0.70,0.80,40000)
    car1 = Car(0.70,0.70,0.70,0.70)
    
    team_1 = Team("Aston Martin",500000,driver1,driver2,car1)
    
    driver3 = Driver("Carlos",0.90,0.87,60000)
    driver4 = Driver("Kevin",0.72,0.83,50000)
    car2 = Car(0.60,0.50,0.80,0.70)
    
    team_2 = Team("Williams",250000,driver3,driver4,car2)
    
    teams.append(team_1)
    teams.append(team_2)
    
    track1 = Circuit("Spa",70,87.5)

    x = race_sim(teams,track1)

    assert len(x)== 70