"""Client utilities for retrieving census data from Data USA."""

from typing import Any

import requests

DATA_USA_API_URL = "https://api.datausa.io/tesseract/data.jsonrecords"
POPULATION_CUBE = "acs_yg_total_population_5"


def get_population_data(drilldown: str, measure: str) -> dict:
    """Fetch population data from Data USA and return its JSON payload."""
    try:
        response = requests.get(
            DATA_USA_API_URL,
            params={
                "cube": POPULATION_CUBE,
                "drilldowns": f"{drilldown},Year",
                "measures": measure,
            },
            timeout=30,
        )
    except requests.RequestException as exc:
        raise RuntimeError(f"Unable to reach the Data USA API: {exc}") from exc

    if response.status_code != 200:
        raise RuntimeError(
            "Data USA API request failed "
            f"with HTTP status {response.status_code}."
        )

    try:
        payload: Any = response.json()
    except requests.JSONDecodeError as exc:
        raise RuntimeError("Data USA returned an invalid JSON response.") from exc

    if not isinstance(payload, dict):
        raise RuntimeError("Data USA returned an unexpected response structure.")

    return payload
