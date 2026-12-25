# Pytest Practice

Small Python project with unit tests written in [pytest](https://docs.pytest.org/). It covers fixtures, parametrized tests, checking exceptions, and mocking an HTTP request.

## What is inside

- `db.py`: `DataBase`, an in-memory store of users by id. Adding an id that already exists raises `ValueError`.
- `main.py`:
  - `get_weather(city)` calls a weather API with `requests` and raises `ValueError` if the status is not 200.
  - `is_prime(n)` checks whether a number is prime.
  - `add(a, b)` and `divide(a, b)`; dividing by zero raises `ValueError`.
  - `UserManager`, an in-memory store of users by username.
- `test_db.py`: tests for `DataBase` using a fixture that clears the data after each test.
- `test_main.py`: tests for `get_weather` (with `requests.get` mocked by `pytest-mock`), parametrized tests for `is_prime`, and tests for `UserManager`.

## Tech stack

- Python 3.11+
- pytest
- pytest-mock
- requests
- GitHub Actions (runs the tests on every push and pull request)

## Run the tests

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -v
```

## Project structure

```
.
├── .github/workflows/tests.yml
├── db.py
├── main.py
├── test_db.py
├── test_main.py
├── requirements.txt
└── README.md
```
