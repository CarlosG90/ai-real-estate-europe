AI Real Estate Europe
=====================

This repository contains a minimal example of an **AI‑powered real estate assistant** tailored for the European rental market.  The service exposes a simple REST API that estimates monthly rent in euros based on basic property attributes and incorporates publicly available statistics from **Eurostat**.  The project is containerised with Docker so it can be deployed easily on any host that supports containers.

## Features

* **FastAPI backend** – A lightweight web server that accepts property details and returns a predicted rent price in EUR.
* **Eurostat data ingestion** – A helper module that fetches housing price indices from the official Eurostat API.  This can be extended to ingest other open datasets if more granular information is needed.
* **Simple model** – A rule‑based estimator that adjusts a base price per square metre using country‑specific factors and accounts for bedrooms and bathrooms.  This serves as a starting point and can be replaced with a trained machine learning model if desired.
* **Containerisation** – A ready‑made Dockerfile that installs dependencies and runs the API, plus an optional `docker‑compose.yml` for running the service alongside a database or other services.

## Getting Started

To run the application locally using Python:

```bash
cd ai-real-estate-europe
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.  You can test the prediction endpoint with a `POST` request to `/predict`:

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"country":"ES","sq_meters":80,"bedrooms":2,"bathrooms":1}'
```

## Docker

Build and run the container image:

```bash
docker build -t ai-real-estate-europe .
docker run -p 8080:8080 ai-real-estate-europe
```

The service will listen on port **8080** inside the container and be mapped to the same port on your host.  You can then query the API as shown above (but replace the host and port accordingly).

If you need to orchestrate additional services (e.g. a database), a sample `docker-compose.yml` is provided.  It can be customised as needed.

## Limitations & Next Steps

This example uses a very simple pricing model and only a subset of Eurostat’s data.  For a production implementation you should consider:

* Training a machine learning model on historical rental data across European cities.
* Normalising prices over time using consumer price indices (CPI) or other macroeconomic factors.
* Incorporating additional features such as neighbourhood amenities, proximity to transport, and energy efficiency ratings.
* Securing your API if you expose it publicly.

Contributions and improvements are welcome!