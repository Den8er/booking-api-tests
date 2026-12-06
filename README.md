# Booking quality lab

[English](README.md) · [Русский](README.ru.md) · [Open live demo](https://den8er.github.io/booking-api-tests/?lang=en)

Two clients request the same appointment. Explore the API tests that protect the last available slot.

[![Booking quality lab](docs/preview.png)](https://den8er.github.io/booking-api-tests/?lang=en)

## Run the contract suite

From the repository root, use Python 3.11. Create an environment with `python -m venv .venv`. Activate it using `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS/Linux.

```sh
python -m pip install -r requirements.txt
python -m pytest -v

```

[Regression experiment](CASE.md). Start the API with `python -m uvicorn app:app`, then open `http://127.0.0.1:8000/docs`. The single-calendar demo has no user accounts.

## How it works

Start at `test_bookings.py`. A fixed clock and isolated databases make the tests repeatable. Two workers synchronize at a barrier before sending requests. SQLite enforces slot uniqueness after UTC normalization, including equivalent timestamps with different offsets.

The `docs/` directory contains the static case study with sample results. Use the Python entry point above to work with your own inputs.

Denis Matskov · Data Scientist & AI Trainer · [Portfolio](https://den8er.github.io/Den8er/?lang=en)
