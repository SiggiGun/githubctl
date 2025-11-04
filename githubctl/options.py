from enum import Enum

class OutputOptions(str, Enum):
    json = "json"
    table = "table"
    csv = "csv"