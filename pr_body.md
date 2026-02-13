# Security Vulnerability Fixes

This PR addresses several security vulnerabilities identified during the VAPT (Vulnerability Assessment and Penetration Testing) scan of the calculator application.

## Issues Found and Fixed

### 1. Input Validation Vulnerability (Medium Severity)
**File**: `calculator.py`, **Lines**: 38-40
**Issue**: The application accepted user input without proper validation, which could lead to unexpected behavior or error messages that might expose system information.
**Fix**: Added comprehensive input validation:
- Validate that menu choice is a digit between 1-5
- Validate that numeric inputs can be converted to float
- Provide user-friendly error messages instead of generic exceptions

### 2. Division by Zero - Improper Error Handling (Medium Severity)
**File**: `calculator.py`, **Line**: 21
**Issue**: The divide() method would raise a ZeroDivisionError, which is not the most appropriate exception type for business logic validation.
**Fix**: Changed to raise ValueError with a descriptive message "Cannot divide by zero" for better error handling and API consistency.

### 3. Broad Exception Handling (Low Severity)
**File**: `calculator.py`, **Line**: 56
**Issue**: Generic exception handling could mask important errors and make debugging difficult.
**Fix**: 
- Added specific handling for KeyboardInterrupt
- Separated division-specific error handling
- Improved error messages to be more descriptive

## Testing
All existing tests pass, and the test for division by zero has been updated to expect ValueError instead of ZeroDivisionError.

## Security Improvements Summary
- ✅ Input validation and sanitization
- ✅ Proper error handling with meaningful messages
- ✅ Prevention of information leakage through generic errors
- ✅ Graceful handling of edge cases

The application is now more robust against invalid input and provides better user feedback while maintaining all existing functionality.