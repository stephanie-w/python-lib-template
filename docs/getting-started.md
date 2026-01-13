# Getting Started

This guide will help you get started with MyPackage.

## Prerequisites

- Python 3.13 or later
- [uv](https://github.com/astral-sh/uv) installed (recommended)

## Installation

### Using pip

```bash
pip install mypackage
```

### From Source

1. Clone the repository:

```bash
git clone https://github.com/username/mypackage
cd mypackage
```

2. Install dependencies:

```bash
make install
```

3. Install pre-commit hooks (optional but recommended):

```bash
make pre-commit-install
```

### Development Installation

For development work, install with development dependencies:

```bash
make install-dev
```

## Basic Usage

### Importing the Package

```python
import mypackage
```

### Using the Example Functions

The package includes example functions to demonstrate usage:

```python
from mypackage.example import validate_email

# Validate an email address
is_valid = validate_email("user@example.com")
print(f"Email is valid: {is_valid}")  # Output: Email is valid: True

# Invalid email
is_valid = validate_email("invalid-email")
print(f"Email is valid: {is_valid}")  # Output: Email is valid: False

# Empty email raises ValueError
try:
    validate_email("")
except ValueError as e:
    print(f"Error: {e}")  # Output: Error: Email cannot be empty
```

### Using the CLI

If the package includes a CLI entry point:

```bash
# Run the CLI
python -m mypackage --help
```

## Project Structure

Understanding the project structure helps when working with the codebase:

```
mypackage/
├── src/mypackage/          # Source code
│   ├── __init__.py        # Package initialization
│   ├── __about__.py       # Version management
│   ├── example.py         # Example module
│   └── main.py           # CLI entry point (if applicable)
├── tests/                 # Test files
│   └── test_example.py   # Test suite
├── docs/                  # Documentation
├── pyproject.toml        # Project configuration
├── Makefile              # Common commands
└── .pre-commit-config.yaml # Git hooks
```

## Common Tasks

### Running Tests

```bash
# Run all tests
make test

# Run tests with coverage
make test-cov

# Run fast tests (skip slow markers)
make test-fast
```

### Code Quality

```bash
# Lint code
make lint

# Format code
make format

# Type check
make typecheck

# Run all checks (CI)
make ci-check
```

### Building

```bash
# Build package
make build

# Clean build artifacts
make clean
```

## Next Steps

- Explore the [API Reference](api-reference.md) for detailed documentation
- Read the [Development Guide](development.md) for contributing
- Check out the [Contributing Guidelines](contributing.md) if you want to contribute
