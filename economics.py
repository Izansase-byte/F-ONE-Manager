

from classes import Team


def race_eco(teams:list[Team],calendar,results):
    money = []
    for i in range(len(teams) * 2,0,-1):
        money.append(i*70000)
    for i in range(len(teams)):
        x = teams[i]
        x.budget -= int((x.driver_1.salary / len(calendar)) + (x.driver_2.salary / len(calendar)))
        x.budget += money[results]