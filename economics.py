

from classes import Team


def race_eco(teams:list[Team],calendar,results):
    moni1 = 0
    moni2 = 0
    money = []
    for i in range(len(teams) * 2,0,-1):
        money.append(i*70000)
    for i in range(len(teams)):
        moni1 = 0
        moni2 = 0
        x = teams[i]
        x.budget -= int((x.driver_1.salary / len(calendar)) + (x.driver_2.salary / len(calendar)))
        for i in range(len(teams) * 2):
            print(i)
            if results[i][0] == x.driver_1.name: 
                moni1 = money[i]
            elif results[i][0] == x.driver_2.name:
                moni2 = money[i]
        x.budget += moni1 + moni2

    return teams