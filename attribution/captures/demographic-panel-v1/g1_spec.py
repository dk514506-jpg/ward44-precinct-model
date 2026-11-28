#!/usr/bin/env python3
"""Shared G1 constants: universe, variable sets, metric list, deflator."""
import csv
import os

ROOT = "/home/greenknight/ward44-model"
STAGE = os.path.dirname(os.path.abspath(__file__))
E22 = os.path.join(ROOT, "attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv")

with open(E22, newline="") as fh:
    _E22 = list(csv.DictReader(fh))

BG_SET = sorted({r["geoid"] for r in _E22
                 if r["variant"] == "WARD44_ONLY"
                 and r["boundary_mode"] == "INCLUDING_APPROX" and r["geoid"]})
TRACT_SET = sorted({g[:11] for g in BG_SET})

VARS = {
    "00sf1": "P001001,P006002,P007002,P007003,P007005,P007008,H003001,H003003,H004002,H004003",
    "00sf3": "P053001,P037001,P037015,P037016,P037017,P037018,P037032,P037033,P037034,P037035",
    "10sf1": "P001001,P008003,P008004,P008006,P008009,P009002,H003001,H003003,H004002,H004003,H004004",
    "20pl": "P1_001N,P2_002N,P3_003N,P3_004N,P3_006N,P3_009N,H1_001N,H1_003N",
}
_ACS_BASE = ["B01003_001", "B19013_001", "B02001_002", "B02001_003", "B02001_005",
             "B02001_008", "B03003_003", "B25003_001", "B25003_002", "B25003_003",
             "B25002_001", "B25002_003", "B15003_001", "B15003_022", "B15003_023",
             "B15003_024", "B15003_025"]
VARS["acs"] = ",".join(x + s for x in _ACS_BASE for s in ("E", "M"))

METRICS = [
    "population_total", "median_household_income", "white_alone_share",
    "black_alone_share", "asian_alone_share", "two_or_more_races_share",
    "hispanic_or_latino_share", "owner_occupied_units", "renter_occupied_units",
    "owner_occupied_share", "vacancy_rate", "bachelors_plus_share",
]

DEFLATOR_NAME = "BLS CPI-U, U.S. city average, all urban consumers, annual average, 1982-84=100"
DEFLATOR = {"1990": 130.7, "2000": 172.2, "2010": 218.056, "2013": 232.957,
            "2019": 255.657, "2020": 258.811, "2023": 304.702, "2024": 313.689}
BASE_YEAR_INDEX = 304.702

# era -> (grain, source tag list)
ERA = {
    "1990": ("TRACT", []),
    "2000": ("TRACT", ["00sf1", "00sf3"]),
    "2010": ("BLOCK-GROUP", ["10sf1"]),
    "2020": ("BLOCK-GROUP", ["20pl"]),
    "ACS2019": ("BLOCK-GROUP", ["acs"]),
    "ACS2024": ("BLOCK-GROUP", ["acs"]),
}
ACS_VINTAGES = {"ACS2019": "2019/acs/acs5", "ACS2024": "2024/acs/acs5"}
