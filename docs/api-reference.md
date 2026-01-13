# API Reference

This page contains the complete API documentation for MyPackage, automatically generated from the source code docstrings.

## Package Overview

::: mypackage
    options:
      show_root_heading: false
      show_root_full_path: false
      heading_level: 2

## Modules

### example Module

The `example` module contains example functions demonstrating the package's functionality.

::: mypackage.example
    options:
      show_root_heading: false
      show_root_full_path: false
      heading_level: 3

## Functions

### validate_email

::: mypackage.example.validate_email
    options:
      heading_level: 4
      show_source: true

## Version Information

The package version can be accessed through the `__about__` module:

```python
from mypackage import __version__
print(f"MyPackage version: {__version__}")
```

## Import Examples

```python
# Import the entire package
import mypackage

# Import specific modules
from mypackage import example

# Import specific functions
from mypackage.example import validate_email

# Access version
from mypackage import __version__
```

## Error Handling

All functions in MyPackage follow consistent error handling patterns:

- **Input validation errors**: Raise `ValueError` with descriptive messages
- **Type errors**: Let Python's built-in type checking handle incorrect types
- **Documentation**: All functions include comprehensive docstrings with examples

## Testing

The API is thoroughly tested. You can run the tests with:

```bash
make test
```

See the [Development Guide](development.md) for more information on testing.
