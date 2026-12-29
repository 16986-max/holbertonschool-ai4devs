# Structured Bug Reports

## Bug Report - bug1.py
- **File**: `bug_snippets/bug1.py` (fixed: `bug_fixes/bug1_fixed.py`)
- **Summary**: Off-by-one and boundary slicing error when returning the last `n` elements.
- **Root Cause**: `start_index = len(items) - n + 1` skipped one element, and the `n == len(items)` branch returned `items[1:]`.
- **Resolution**: AI suggested slicing from `len(items) - n`; manually added guards for empty lists, `n <= 0`, and `n >= len(items)` returning `items[-n:]`.
- **Lesson Learned**: Always test boundary inputs (`n = 0`, `n == len(items)`, empty lists) rather than only typical slices.

## Bug Report - bug2.js
- **File**: `bug_snippets/bug2.js` (fixed: `bug_fixes/bug2_fixed.js`)
- **Summary**: Syntax error preventing `formatPrices` from parsing.
- **Root Cause**: Missing closing brace `}` for the `for` loop before `return results;`.
- **Resolution**: AI diagnosed the missing brace; manually closed the `for` loop and verified execution with `node`.
- **Lesson Learned**: Catch structural syntax issues early with linters or a quick runtime check before debugging logic.

## Bug Report - bug3.py
- **File**: `bug_snippets/bug3.py` (fixed: `bug_fixes/bug3_fixed.py`)
- **Summary**: Runtime `ZeroDivisionError` while computing average scores.
- **Root Cause**: `totals[name] / 0` divided by the literal `0` instead of `counts[name]`.
- **Resolution**: AI suggested dividing by `counts[name]`; manually switched to safe `.items()` iteration with a zero-count guard.
- **Lesson Learned**: Never leave placeholder divisors in code and guard denominators before division.

## Bug Report - bug4.c
- **File**: `bug_snippets/bug4.c` (fixed: `bug_fixes/bug4_fixed.c`)
- **Summary**: Misuse of `sizeof` on a pointer and potential buffer overflow in `build_greeting`.
- **Root Cause**: `sizeof(output)` evaluated to the pointer size instead of `output_size`, and `strcat` did not enforce the destination capacity.
- **Resolution**: AI recommended `snprintf` with `output_size`; manually added `NULL`/zero-size checks and assertion tests for both normal and truncated buffers.
- **Lesson Learned**: In C, function parameters decay to pointers, so always pass and use explicit buffer lengths.

## Bug Report - bug5.js
- **File**: `bug_snippets/bug5.js` (fixed: `bug_fixes/bug5_fixed.js`)
- **Summary**: Logical error in `findAverage` returning the sum instead of the mean.
- **Root Cause**: `return sum;` omitted division by `numbers.length`.
- **Resolution**: AI-suggested fix (`return sum / numbers.length;`) matched the required behavior; verified with `console.log` checks.
- **Lesson Learned**: Passing execution without `SyntaxError` does not guarantee correctness; validate outputs against thresholds.
