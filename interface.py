from rich.console import Console
from rich.table import Table

import models
import classes



def print_positions(teams):
    table_1 = Table(title="Drivers Championship",title_style="Cyan")
    models.championship(teams)