"""
Utility functions for the AI Real Estate Europe project.

Currently provides a basic currency conversion helper.  In a real system you
would fetch live exchange rates from a financial API; here we supply static
conversion rates for demonstration purposes.
"""

from __future__ import annotations


def convert_to_eur(amount: float, currency: str) -> float:
    """Convert a monetary amount to euros using fixed rates.

    Parameters
    ----------
    amount : float
        The amount of money to convert.
    currency : str
        The three‑letter currency code (e.g. "GBP", "CHF", "SEK").

    Returns
    -------
    float
        The equivalent amount in euros.
    """
    rates = {
        "GBP": 1.15,  # British pound to euro
        "CHF": 1.03,  # Swiss franc to euro
        "SEK": 0.09,  # Swedish krona to euro
    }
    rate = rates.get(currency.upper(), 1.0)
    return amount * rate