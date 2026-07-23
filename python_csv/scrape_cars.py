#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jul 23 11:43:11 2026

@author: vladik
"""

"""Scrape the cars example from a historical Wikipedia page."""

from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup


URL = (
    "https://en.wikipedia.org/w/index.php?"
    "title=Comma-separated_values&oldid=1298261248"
)

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 Safari/537.36"
    )
}


def scrape_cars_table() -> pd.DataFrame:
    """Download the page and return the cars example as a DataFrame."""

    response = requests.get(
        URL,
        headers=HEADERS,
        timeout=30,
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for table in soup.find_all("table"):
        rows = table.find_all("tr")

        if not rows:
            continue

        headings = [
            cell.get_text(" ", strip=True)
            for cell in rows[0].find_all(["th", "td"])
        ]

        expected_headings = [
            "Year",
            "Make",
            "Model",
            "Description",
            "Price",
        ]

        if headings == expected_headings:
            data = []

            for row in rows[1:]:
                cells = [
                    cell.get_text(" ", strip=True)
                    for cell in row.find_all(["th", "td"])
                ]

                if len(cells) == len(expected_headings):
                    data.append(cells)

            return pd.DataFrame(
                data,
                columns=expected_headings,
            )

    raise ValueError("The cars table was not found on the webpage.")


def main() -> None:
    """Scrape the table, display it and save it as CSV."""

    cars = scrape_cars_table()

    print(cars)

    output_path = Path(__file__).resolve().parent / "cars.csv"

    cars.to_csv(
        output_path,
        index=False,
    )

    print(f"\nCSV saved to: {output_path}")


if __name__ == "__main__":
    main()