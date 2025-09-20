"""
Functions for ingesting external data used by the AI Real Estate Europe service.

The primary source at present is the Eurostat API, which publishes the
quarterly house price index (HPI) and related statistics for EU member
states.  This module fetches the HPI for a given country and returns a
pandas DataFrame with the time identifier and corresponding index value.

Eurostat documentation: https://ec.europa.eu/eurostat/web/json-and-unicode-web-services
"""

from __future__ import annotations

import requests
import pandas as pd

EUROSTAT_BASE_URL = (
    "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data"
)

def get_eurostat_rent_data(country: str) -> pd.DataFrame:
    """Fetch Eurostat house price index data for the specified country.

    This function calls the Eurostat API to retrieve the quarterly house price
    index (HPI) for a given ISO 3166‑1 alpha‑2 country code.  The data is
    returned as a DataFrame with two columns: `time_geo` (a combined time
    period and geography key) and `price_index` (the index value).  If the
    API call fails or returns an unexpected response, an exception is raised.

    Note: While Eurostat provides an index rather than actual prices, this
    information can be used for normalising or comparing rent levels across
    countries or time periods.  For actual price estimation the model in
    `model.py` is used.

    Parameters
    ----------
    country : str
        Two‑letter ISO country code (e.g. "ES", "FR").  Eurostat expects
        uppercase codes.

    Returns
    -------
    pd.DataFrame
        A DataFrame with columns `time_geo` and `price_index`.
    """

    indicator = "prc_hpi_q"  # House Price Index, quarterly
    params = {
        "geo": country.upper(),
        "unit": "I15",  # Index (2015 = 100)
    }
    url = f"{EUROSTAT_BASE_URL}/{indicator}"
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()
    # `value` is a dict where keys are observation keys and values are index values
    values = data.get("value", {})
    df = pd.DataFrame(values.items(), columns=["time_geo", "price_index"])
    return df