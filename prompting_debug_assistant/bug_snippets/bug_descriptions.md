## Bug 1 - bug1.py
**Intended Behavior**: Return the last n items of a list.
**Issue Type**: Off-by-one error.
**Notes**: The function fails when n == len(items) and shifts the starting index by one.

## Bug 2 - bug2.js
**Intended Behavior**: Apply a percentage discount to an array of prices and return formatted strings.
**Issue Type**: Syntax error.
**Notes**: Missing closing brace `}` for the `for` loop in `formatPrices`.

## Bug 3 - bug3.py
**Intended Behavior**: Parse `"name:score"` strings and compute each person's average score.
**Issue Type**: Runtime exception.
**Notes**: Divides by literal `0`, raising a `ZeroDivisionError`.

## Bug 4 - bug4.c
**Intended Behavior**: Safely copy a greeting prefix and append the username into `output` without overflowing `output_size`.
**Issue Type**: Misuse of data types or libraries.
**Notes**: Uses `sizeof(output)` (pointer size) instead of `output_size`, and `strcat` can overflow the buffer.

## Bug 5 - bug5.js
**Intended Behavior**: Compute the arithmetic mean of a numeric array and check whether it meets a threshold.
**Issue Type**: Logical error.
**Notes**: `findAverage` returns `sum` instead of `sum / numbers.length`.
