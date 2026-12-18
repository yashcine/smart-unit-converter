# Smart Unit Converter (Command Line)

A beginner-friendly Python command-line application that converts length, weight, and temperature. It validates user input, handles unsupported units, and rejects temperatures below absolute zero.

## Features

- **Length:** km, m, cm, inch
- **Weight:** kg, g, lb
- **Temperature:** C, F, K
- Separate conversion functions with docstrings
- Friendly input validation for non-numeric values and unknown units
- Rejects temperatures below absolute zero (0 K)
- Repeats conversions until the user chooses Quit
- Automated tests using Python's built-in `unittest`

## Requirements

- Python 3.8 or later
- No third-party packages are required

## Files

- `converter.py` — application code
- `test_converter.py` — automated tests

## How to run

Open a terminal in this folder and run:

```bash
python converter.py
```

## How to run the tests

```bash
python -m unittest -v
```

You can also use pytest if it is installed:

```bash
python -m pytest
```

## Sample session

```text
=== SMART UNIT CONVERTER ===
1. Length
2. Weight
3. Temperature
4. Quit
Choose an option (1-4): 3
Temperature units: C, F, K
Convert from: C
Convert to: F
Enter value: abc
Please enter a number, such as 12 or 3.5.
Enter value: 100
100 C = 212.0000 F

=== SMART UNIT CONVERTER ===
1. Length
2. Weight
3. Temperature
4. Quit
Choose an option (1-4): 4
Thank you for using Smart Unit Converter!
```

## Notes

- Unit names are case-insensitive (`c` and `C` both work).
- A temperature below absolute zero is rejected and the program asks for the value again.
- Conversion values are displayed to four decimal places.
