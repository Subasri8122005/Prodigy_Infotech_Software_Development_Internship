# Prodigy Infotech – Software Development Internship

A collection of five Python projects completed as part of the Prodigy Infotech Software Development Internship.

## Projects

### 1. Smart Temperature Converter
- Converts temperatures between Celsius, Fahrenheit, and Kelvin.
- Validates temperature inputs.
- Maintains conversion history using JSON.
- Includes automated tests.

### 2. Number Guessing Game
- Interactive number guessing game with three difficulty levels.
- Provides hints and tracks attempts.
- Stores scores and player statistics in JSON.
- Includes automated tests.

### 3. Contact Management System
- Add, view, search, update, and delete contacts.
- Validates names, phone numbers, and email addresses.
- Detects duplicate contact details.
- Uses JSON for data storage.

### 4. Sudoku Solver
- Solves 9×9 Sudoku puzzles using the backtracking algorithm.
- Validates rows, columns, and 3×3 boxes.
- Detects invalid and unsolvable puzzles.
- Includes automated tests.

### 5. E-commerce Web Scraper
- Extracts book names, prices, ratings, and product URLs.
- Uses Requests and BeautifulSoup.
- Exports collected data into CSV format.
- Includes error handling and automated tests.

## Technologies Used

- Python
- Requests
- BeautifulSoup
- CSV and JSON
- Pytest
- Git and GitHub

## How to Run

Clone this repository:

```bash
git clone https://github.com/Subasri8122005/Prodigy_Infotech_Software_Development_Internship.git
```

Open the required project folder:

```bash
cd Task_01_Temperature_Converter
```

Run the Python application:

```bash
py main.py
```

For Task 05, install dependencies first:

```bash
cd Task_05_Web_Scraping
py -m pip install -r requirements.txt
py main.py
```

## Running Tests

From the relevant task folder, run:

```bash
py -m pytest -v
```

## Author

Subasri S