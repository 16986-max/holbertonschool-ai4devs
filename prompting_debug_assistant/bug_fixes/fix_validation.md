# Fix Validation

## Bug 1 - bug1_fixed.py
- **Input**: `["a", "b", "c", "d", "e"]`, `n = 5` (and `n = 2`)
- **Expected Output**: `["a", "b", "c", "d", "e"]` (and `["d", "e"]`)
- **Actual Output**: `["a", "b", "c", "d", "e"]` (and `["d", "e"]`) ✅
- **Manual Tweaks**: Added explicit guards for empty lists and `n >= len(items)`.

## Bug 2 - bug2_fixed.js
- **Input**: `[19.99, 45.5, 120.0]`, `discountPercent = 15`
- **Expected Output**: `["$16.99", "$38.68", "$102"]`
- **Actual Output**: `["$16.99", "$38.68", "$102"]` ✅
- **Manual Tweaks**: Closed the `for` loop with `}`.

## Bug 3 - bug3_fixed.py
- **Input**: `["Ali:80", "Ayse:90", "Ali:100"]`
- **Expected Output**: `{"Ali": 90.0, "Ayse": 90.0}`
- **Actual Output**: `{"Ali": 90.0, "Ayse": 90.0}` ✅
- **Manual Tweaks**: Guarded against zero counts before dividing.

## Bug 4 - bug4_fixed.c
- **Input**: `"Elcin_Developer_Account"`, `buffer[64]` (and `small_buffer[12]`)
- **Expected Output**: `"Hello, Elcin_Developer_Account"` (and safe NUL-terminated truncation)
- **Actual Output**: `"Hello, Elcin_Developer_Account"` (and safe truncation) ✅
- **Manual Tweaks**: Replaced `strncpy`/`strcat` + `sizeof(output)` with bounds-checked `snprintf(..., output_size, ...)`.

## Bug 5 - bug5_fixed.js
- **Input**: `[70, 80, 90]`, `threshold = 85`
- **Expected Output**: `Average: 80`, `Passed: false`
- **Actual Output**: `Average: 80`, `Passed: false` ✅
- **Manual Tweaks**: None beyond dividing `sum` by `numbers.length`.
