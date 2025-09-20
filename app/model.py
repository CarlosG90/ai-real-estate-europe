"""
Rule‑based model for estimating rental prices.

This simple model serves as a placeholder.  It computes the estimated rent
based on a base price per square metre and adjusts it according to the
country, number of bedrooms, and number of bathrooms.  For a more accurate
solution you can replace this class with a machine learning model trained
on historical rental data.
"""

from __future__ import annotations


class PriceEstimator:
    """Estimate monthly rent using a basic rule‑based formula."""

    def __init__(self) -> None:
        # Base price per square metre (EUR).  This value can be calibrated
        # using actual rental market data; here it is set arbitrarily.
        self.base_price_per_sqm = 12.0

        # Country‑specific adjustment factors.  These multipliers reflect
        # relative cost differences between countries.  The default is 1.0.
        self.country_adjustments = {
            "ES": 0.9,  # Spain
            "FR": 1.3,  # France
            "DE": 1.2,  # Germany
            "IT": 1.0,  # Italy
            "NL": 1.4,  # Netherlands
        }

    def predict_rent(
        self,
        country: str,
        sq_meters: float,
        bedrooms: int,
        bathrooms: int,
    ) -> float:
        """Compute the predicted monthly rent.

        The formula used is:

            rent = (base_price_per_sqm * sq_meters * country_factor)
                    + bedrooms * 150
                    + bathrooms * 100

        where `country_factor` is a multiplier based on the country code.

        Parameters
        ----------
        country : str
            ISO 3166‑1 alpha‑2 country code.
        sq_meters : float
            Floor area of the property in square metres.
        bedrooms : int
            Number of bedrooms.
        bathrooms : int
            Number of bathrooms.

        Returns
        -------
        float
            Estimated rent in euros.
        """
        factor = self.country_adjustments.get(country.upper(), 1.0)
        rent = self.base_price_per_sqm * sq_meters * factor
        rent += bedrooms * 150
        rent += bathrooms * 100
        # Round to two decimal places for neatness
        return round(rent, 2)