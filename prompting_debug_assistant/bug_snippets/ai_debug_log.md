# AI Debug Log

## Bug 1 - bug1.py
**AI Diagnosis**: `get_last_n_items` uses `start_index = len(items) - n + 1` (skipping one element) and returns `items[1:]` when `n == len(items)`.
**Suggested Fix**: Return `items[-n:]` (or compute `start_index = max(0, len(items) - n)` and handle `n <= 0`).
**Alternative Fixes Tested**: Tested `items[len(items) - n:]` with `n == len(items)` and `n == 2`; also verified guard `if n <= 0: return []`.
**Result**: Fix works as expected.

## Bug 2 - bug2.js
**AI Diagnosis**: `SyntaxError` in `formatPrices`: the `for` loop is missing its closing `}` brace before `return results;`.
**Suggested Fix**: Add `}` after `results.push(...)` to close the `for` loop.
**Alternative Fixes Tested**: None (syntax error prevents parsing until the brace is closed).
**Result**: Fix works as expected.

## Bug 3 - bug3.py
**AI Diagnosis**: `ZeroDivisionError` in `parse_scores`: `totals[name] / 0` divides by the literal `0` instead of `counts[name]`.
**Suggested Fix**: Replace `totals[name] / 0` with `totals[name] / counts[name]` (with a `counts[name] == 0` guard if needed).
**Alternative Fixes Tested**: Tested `counts[name]` division on `["Ali:80", "Ayse:90", "Ali:100"]` -> `{'Ali': 90.0, 'Ayse': 90.0}`.
**Result**: Fix works as expected.

## Bug 4 - bug4.c
**AI Diagnosis**: In `build_greeting`, `sizeof(output)` evaluates to the pointer size (typically 8 bytes on 64-bit systems), not `output_size`, and `strcat(output, username)` can overflow `output`.
**Suggested Fix**: Use `output_size` with `snprintf(output, output_size, "%s%s", prefix, username)` (or bounds-checked `strncat`).
**Alternative Fixes Tested**: Tested `snprintf` with `buffer[64]` and a long username; verified NUL termination and no buffer overrun.
**Result**: Fix works as expected.

## Bug 5 - bug5.js
**AI Diagnosis**: Logical error in `findAverage`: it returns `sum` instead of the arithmetic mean `sum / numbers.length`.
**Suggested Fix**: Change `return sum;` to `return sum / numbers.length;`.
**Alternative Fixes Tested**: Tested `findAverage([70, 80, 90])` -> `80`, and `isPassing([70, 80, 90], 85)` -> `false`.
**Result**: Fix works as expected.
