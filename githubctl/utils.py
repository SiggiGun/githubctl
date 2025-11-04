from typing import List 
import sys
from options import OutputOptions
import csv
from rich import print_json
from rich.console import Console
from rich.table import Table
import json

def print_beauty(list_of_dicts: List[dict], output: OutputOptions):
    
    if output == OutputOptions.csv:
        fieldnames = list_of_dicts[0].keys()
        writer = csv.DictWriter(sys.stdout, fieldnames=fieldnames)
    
        writer.writeheader()
        writer.writerows(list_of_dicts)
    
    elif output == OutputOptions.json:
        print_json(json.dumps(list_of_dicts))

    elif output == OutputOptions.table:
        table = Table()
        headers = list_of_dicts[0].keys()
        for header in headers:
            table.add_column(str(header))
        
        for repo in list_of_dicts:
           table.add_row(*[str(r) for r in repo.values()])

        console = Console()
        console.print(table)
        