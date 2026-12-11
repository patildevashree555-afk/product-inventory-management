# Product Inventory Management System

A simple Python application for calculating product totals, applying discounts,
checking stock availability, validating input, handling exceptions, and
recording activity in a log file.

## Features

- `calculate_total_price(price, quantity)` calculates the product total.
- `apply_discount(total, discount_percent)` applies a discount from 0% to 100%.
- `check_stock(available_stock, requested_quantity)` checks stock availability.
- Clear `TypeError` and `ValueError` validation.
- Logging of successful calculations, stock checks, warnings, and errors.
- Automated pytest tests, including valid, boundary, and invalid inputs.
- Ruff linting and formatting configuration.

## Requirements

- macOS
- Python 3.10 or newer
- Internet connection for installing the development tools

## macOS setup

Open **Terminal**, then go to the folder where you extracted this project.
For example:

```bash
cd ~/Downloads/product-inventory-management
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required development tools:

```bash
python -m pip install --upgrade pip
python -m pip install pytest ruff
```

## Run the application

```bash
python inventory.py
```

Enter the product price, quantity, discount percentage, and available stock
when prompted. The application creates `application.log` in this folder.

## Run the tests

```bash
pytest -v
```

## Ruff code-quality checks

Check the files:

```bash
ruff check .
```

Apply automatic safe fixes:

```bash
ruff check --fix .
```

Format the Python files:

```bash
ruff format .
```

Run the check again after formatting:

```bash
ruff check .
```

A successful lint check displays `All checks passed!`. Pytest should report
all tests as passed.

## Screenshots for submission

After running the commands above on your Mac, take screenshots showing:

1. The successful output of `pytest -v`.
2. The successful output of `ruff check .`.

On macOS, use **Shift + Command + 4** to capture a selected area, or
**Shift + Command + 5** for screenshot options. Save the screenshots in this
project folder before submitting, if your classroom platform requires them.

## Project structure

```text
product-inventory-management/
├── inventory.py
├── test_inventory.py
├── README.md
├── .gitignore
└── application.log   # generated when the application runs
```

## GitHub submission

Create a repository named `product-inventory-management`, then upload the
project files. Do not upload `.venv/`, cache folders, or generated Python
bytecode. Add your actual GitHub repository URL to your classroom submission.
