from rich.console import Console
from rich.table import Table

import classes
import models


def print_positions(teams):
    console = Console()
    table_1 = Table(title="Drivers Championship", title_style="Cyan")
    table_2 = Table(title="Team Championship", title_style="Red")
    tables = models.championship(teams)
    table_1.add_column("Driver")
    table_1.add_column("Points")
    for i in range(tables[0][0]):
        table_1.add_row(tables[1][i][0], tables[1][i][0])
    for i in range(tables[0][1]):
        table_2.add_row(tables[0][i][0], tables[1][i][0])
    console.print(table_1)
    console.print(table_2)
