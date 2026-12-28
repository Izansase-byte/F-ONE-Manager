import json

from dataclasses import asdict


def save_file(file,teams,calendar,selected_team,current_round,current_season):
    team_data = []

    for i in range(len(teams)):
        team = teams[i]
        team_data.append(asdict(team))
    
    x = {"Calendar":calendar  ,"teams_data":team_data ,"Selected_team": selected_team ,"Current_round":current_round ,"Current_season": current_season
    }
    with open(file,"w"):
        json.dump(x,file,indent = 4)

def load_files (file,teams):
    for i in range(len(x))
        team_[i].append(i)