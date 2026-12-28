import random

from classes import Team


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