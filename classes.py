from dataclasses import dataclass


@dataclass
class Circuit:
    name: str
    laps: int
    base_lap_time: float


@dataclass
class Car:
    engine: float
    aerodynamics: float
    chassis: float
    reliability: float


@dataclass
class Driver:
    name: str
    skill: float
    consistency: float
    salary: int
    points: int = 0


@dataclass
class Team:
    name: str
    budget: int
    driver_1: Driver
    driver_2: Driver
    team_car: Car
    points: int = 0
