"""
FastAPI entrypoint for the AI Real Estate Europe service.

Exposes two endpoints:

* GET `/` – simple health check returning a welcome message.
* POST `/predict` – accepts property attributes and returns an estimated rent
  in euros.
* GET `/eurostat/{country}` – returns raw Eurostat data for the specified
  country code as a list of dicts.  Useful for debugging and inspection.

The application uses a very simple rule‑based estimator; see `model.py` for
details.  For production use you should replace this with a trained model.
"""

from fastapi import FastAPI
from pydantic import BaseModel, Field

from .model import PriceEstimator
from .data_ingestion import get_eurostat_rent_data


app = FastAPI(title="AI Real Estate Europe")
estimator = PriceEstimator()


class PropertyInput(BaseModel):
    """Schema for incoming prediction requests."""

    country: str = Field(
        ...,
        description="ISO 3166‑1 alpha‑2 country code (e.g. ES, FR, DE)",
        min_length=2,
        max_length=2,
    )
    sq_meters: float = Field(
        ...,
        gt=0,
        description="Property size in square metres",
    )
    bedrooms: int = Field(
        ...,
        ge=0,
        description="Number of bedrooms",
    )
    bathrooms: int = Field(
        ...,
        ge=0,
        description="Number of bathrooms",
    )


@app.get("/")
def root() -> dict[str, str]:
    """Health check endpoint."""
    return {"message": "AI Real Estate Europe API is running"}


@app.post("/predict")
def predict_price(data: PropertyInput) -> dict[str, float]:
    """Return an estimated monthly rent in euros for the given property."""
    rent = estimator.predict_rent(
        country=data.country.upper(),
        sq_meters=data.sq_meters,
        bedrooms=data.bedrooms,
        bathrooms=data.bathrooms,
    )
    return {"estimated_rent_eur": rent}


@app.get("/eurostat/{country}")
def get_data(country: str) -> list[dict[str, float]]:
    """Expose raw Eurostat rent index data for a given country code."""
    df = get_eurostat_rent_data(country.upper())
    return df.to_dict(orient="records")