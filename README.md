# Smart Unit Converter

A command-line program that converts length, weight and temperature units. It shows a menu, reads input with `input()`, and handles bad input without crashing.

## Supported units

- **Length:** km, m, cm, inch
- **Weight:** kg, g, lb
- **Temperature:** C, F, K (lowercase also works)

## Requirements

- Python 3.10 or newer: https://www.python.org/downloads/

## How to run

1. Open a terminal in this folder.
2. Start the program:

   ```
   py converter.py
   ```

   (On Mac/Linux, use `python3 converter.py`.)

3. Pick an option from the menu, enter a value, then the from-unit and to-unit.
4. Choose `4` to quit.

## How to test

```
py -m unittest -v
```

You should see `Ran 7 tests` and `OK`.

## Project files

- `converter.py`: the conversion functions and the menu
- `test_converter.py`: unit tests for the conversion functions
- `README.md`: this file

## Sample session

```
--- UNIT CONVERTER ---
1. Length
2. Weight
3. Temperature
4. Quit
Choose an option (1-4): abc
Invalid choice, try again.

--- UNIT CONVERTER ---
1. Length
2. Weight
3. Temperature
4. Quit
Choose an option (1-4): 1
Enter a value: abc
That is not a valid number. Try again.
Enter a value: 3
From unit: km
To unit: m
3.0 km = 3000.0 m

--- UNIT CONVERTER ---
1. Length
2. Weight
3. Temperature
4. Quit
Choose an option (1-4): 3
Enter a value: 100
From unit: C
To unit: F
100.0 C = 212.0 F

--- UNIT CONVERTER ---
1. Length
2. Weight
3. Temperature
4. Quit
Choose an option (1-4): 3
Enter a value: -1
From unit: K
To unit: C
Error: Temperature cannot be below absolute zero

--- UNIT CONVERTER ---
1. Length
2. Weight
3. Temperature
4. Quit
Choose an option (1-4): 1
Enter a value: 5
From unit: mile
To unit: km
Error: Unknown length unit

--- UNIT CONVERTER ---
1. Length
2. Weight
3. Temperature
4. Quit
Choose an option (1-4): 4
Goodbye!
```

## Error handling

- Non-numeric values (`abc`, `12,5`, empty input) show a message and ask again.
- Unknown units show an error message and return to the menu.
- Temperatures below absolute zero (-273.15 °C, 0 K, -459.67 °F) are refused.