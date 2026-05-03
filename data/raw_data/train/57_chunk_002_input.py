import numpy as np
import pandas as pd


STATE_ABBREVIATIONS = {
    "California": "CA", "Texas": "TX", "Florida": "FL", "New York": "NY",
    "Pennsylvania": "PA", "Illinois": "IL", "Ohio": "OH", "Georgia": "GA",
    "North Carolina": "NC", "Michigan": "MI", "New Jersey": "NJ", "Virginia": "VA",
    "Washington": "WA", "Arizona": "AZ", "Tennessee": "TN", "Massachusetts": "MA",
    "Indiana": "IN", "Maryland": "MD", "Missouri": "MO", "Wisconsin": "WI",
    "Colorado": "CO", "Minnesota": "MN", "South Carolina": "SC", "Alabama": "AL",
    "Louisiana": "LA", "Kentucky": "KY", "Oregon": "OR", "Oklahoma": "OK",
    "Connecticut": "CT", "Utah": "UT", "Nevada": "NV", "Iowa": "IA",
    "Puerto Rico": "PR", "Arkansas": "AR", "Kansas": "KS", "Mississippi": "MS",
    "New Mexico": "NM", "Nebraska": "NE", "Idaho": "ID", "West Virginia": "WV",
    "Hawaii": "HI", "New Hampshire": "NH", "Maine": "ME", "Montana": "MT",
    "Rhode Island": "RI", "Delaware": "DE", "South Dakota": "SD",
    "North Dakota": "ND", "Alaska": "AK", "District of Columbia": "DC",
    "Vermont": "VT", "Wyoming": "WY", "Guam[11]": "GU",
    "U.S. Virgin Islands[12]": "VI", "American Samoa[13]": "AS",
    "Northern Mariana Islands[14]": "MP",
}


def get_online_state_population() -> pd.DataFrame:
    population_tables = pd.read_html(
        "https://en.wikipedia.org/wiki/List_of_U.S._states_and_territories_by_population",
        header=1,
    )
    population = population_tables[0].copy()
    population = population.rename(columns={
        population.columns[0]: "state_name",
        population.columns[2]: "population",
    })

    population["state_code"] = population["state_name"].map(STATE_ABBREVIATIONS)
    population = population[["state_code", "population"]].dropna()
    return population.sort_values("population", ascending=False)


def compute_legislator_to_population_ratio() -> pd.DataFrame:
    population = get_online_state_population()
    legislators = pd.read_csv("legislators.csv")

    legislator_counts = (
        legislators.groupby("state")
        .size()
        .reset_index(name="legislator_count")
    )

    combined = legislator_counts.merge(
        population,
        left_on="state",
        right_on="state_code",
        how="inner",
    )
    combined["ratio"] = combined["legislator_count"] / combined["population"]

    return (
        combined[["population", "state_code", "ratio", "legislator_count"]]
        .drop_duplicates()
        .reset_index(drop=True)
        .sort_values("ratio", ascending=True)
    )
