from typing import Any


def extract_yearly_records(api_response: dict) -> list:
   
    records = api_response.get("data", [])
    if not isinstance(records, list):
        return []
    return records


def calculate_average_growth(records: list) -> float:
    
    populations: list[int] = []

    for record in records:
        if not isinstance(record, dict):
            continue

        population: Any = record.get("Population")
        try:
            populations.append(int(population))
        except (TypeError, ValueError):
            continue

    if not populations:
        raise ValueError("No valid population values were found in the records.")

    return sum(populations) / len(populations)


def format_census_log(year: str, pop_count: int) -> str:
   
    return f"Census Year: {year} | Recorded Population: {pop_count:,}"

