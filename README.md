# SWE Bench Example - Buggy Calculator

This is a simple Python calculator application with a deliberate bug to demonstrate how the Vibe agent can identify and fix issues.

## The Bug

The calculator has a bug in the division function where it doesn't handle division by zero properly, causing a runtime error instead of returning a meaningful error message.

## How to Use

1. Install Python 3.8+
2. Run `python calculator.py`
3. Try dividing by zero to see the bug

## Expected Behavior

The calculator should handle division by zero gracefully and return an error message instead of crashing.

## Files

- `calculator.py`: Main calculator implementation with the bug
- `test_calculator.py`: Unit tests that demonstrate the bug
- `requirements.txt`: Python dependencies

## Running Tests

```bash
python -m pytest test_calculator.py -v
```

The test `test_divide_by_zero` should fail, demonstrating the bug.