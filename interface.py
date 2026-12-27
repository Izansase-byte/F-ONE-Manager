from rich.console import Console
from rich.table import Table

import models


def print_positions(teams):
    console = Console()

    team_standings, driver_standings = models.championship(teams)

    table_1 = Table(
        title="Drivers Championship",
        title_style="cyan"
    )

    table_2 = Table(
        title="Constructors Championship",
        title_style="red"
    )

    table_1.add_column("Position", justify="center")
    table_1.add_column("Driver")
    table_1.add_column("Points", justify="right")

    table_2.add_column("Position", justify="center")
    table_2.add_column("Team")
    table_2.add_column("Points", justify="right")

    for position, (name, points) in enumerate(
        driver_standings, start=1
    ):
        table_1.add_row(str(position), name, str(points))

    for position, (name, points) in enumerate(
        team_standings, start=1
    ):
        table_2.add_row(str(position), name, str(points))

    console.print(table_1)
    console.print(table_2)

