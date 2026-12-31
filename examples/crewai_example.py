"""CrewAI example: call the PolyOdds status endpoint as a tool."""

import requests
from crewai.tools import tool


@tool("PolyOdds status")
def polyodds_status() -> dict:
    """Return the live PolyOdds API status."""
    response = requests.get("https://www.polyoddsai.com/api/v1/status", timeout=30)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    print(polyodds_status.run())
