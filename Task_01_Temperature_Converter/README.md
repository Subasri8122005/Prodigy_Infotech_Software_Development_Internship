# Smart Temperature Converter

A Python-based temperature conversion application developed as part of the **Prodigy Infotech Software Development Internship – Task 01**.

## Features

- Convert temperatures between Celsius, Fahrenheit, and Kelvin.
- Display all three temperature values in one result.
- Validate temperature inputs.
- Prevent values below absolute zero.
- Maintain conversion history.
- Save history permanently using JSON storage.
- Handle invalid inputs and errors.
- Automated testing using Pytest.

## Technologies Used

- Python
- JSON
- Pytest

## Project Structure

```text
Task_01_Temperature_Converter/
│
├── main.py
├── test_main.py
├── history.json
└── README.md
```

`history.json` is automatically created when the first conversion is saved.

## How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
py main.py
```

## Menu Options

1. Celsius
2. Fahrenheit
3. Kelvin
4. View Conversion History
5. Exit

## Run Automated Tests

Install Pytest if it is not already installed:

```bash
py -m pip install pytest
```

Run the tests:

```bash
py -m pytest -v
```

## Test Results

**9 tests passed successfully.**

The tests cover:
- Celsius to Fahrenheit conversion
- Celsius to Kelvin conversion
- Fahrenheit to Celsius conversion
- Kelvin to Celsius conversion
- Kelvin to Fahrenheit conversion
- Invalid temperature unit
- Absolute zero validation for all three units

## Internship

**Organization:** Prodigy Infotech  
**Task:** Task 01 – Temperature Conversion Program  
**Language:** Python

## Author

Subasri S

