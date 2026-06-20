import json
from datetime import datetime, timezone
from pathlib import Path

from analytics import (
    calculate_average_growth,
    extract_yearly_records,
    format_census_log,
)
from services.census import get_population_data

REPORTS_DIRECTORY = Path(__file__).resolve().parent / "reports"
SUMMARY_PATH = REPORTS_DIRECTORY / "demographic_summary.json"
LEVEL_ONE_THRESHOLD = 320_000_000


def _chronological_records(records: list) -> list:
 
    return sorted(records, key=lambda record: str(record.get("Year", "")))


def main() -> None:
    
    api_response = get_population_data("Nation", "Population")
    records = extract_yearly_records(api_response)

    if len(records) < 3:
        raise ValueError("The API response must contain at least 3 yearly records.")

    chronological_records = _chronological_records(records)
    print("Historical Population Records:")
    for record in chronological_records[:3]:
        print(
            format_census_log(
                str(record["Year"]),
                int(record["Population"]),
            )
        )

    average_population = calculate_average_growth(records)
    print(f"Average Population: {average_population:,.2f}")

    if average_population > LEVEL_ONE_THRESHOLD:
        scale_condition = "Level 1 Macro Scale"
    else:
        scale_condition = "Standard Scale"

    print(f"Regional Tier Status: {scale_condition}")

    summary = {
        "execution_timestamp": datetime.now(timezone.utc).isoformat(),
        "raw_trends": chronological_records,
        "computed_baseline_average": average_population,
        "scale_condition": scale_condition,
    }

    REPORTS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    with SUMMARY_PATH.open("w", encoding="utf-8") as summary_file:
        json.dump(summary, summary_file, indent=2)

    print(f"Summary saved to: {SUMMARY_PATH}")


if __name__ == "__main__":
    main()

