# MyPackage

A modern Python package template with comprehensive development tooling.

## Features

- **Modern tooling**: Uses `uv` for fast dependency management
- **Code quality**: `ruff` for linting and formatting, `mypy` for type checking
- **Testing**: `pytest` with coverage reporting
- **Pre-commit hooks**: Automated code quality checks
- **Comprehensive Makefiles**: Easy development commands
- **Best practices**: Follows Python packaging standards

## Quick Links

- [Getting Started](getting-started.md) - Installation and basic usage
- [API Reference](api-reference.md) - Complete API documentation
- [Development Guide](development.md) - Development workflow and tools
- [Contributing](contributing.md) - How to contribute to the project

## Installation

```bash
# Install the package
pip install mypackage

# Or install in development mode
git clone https://github.com/username/mypackage
cd mypackage
make install
```

## Basic Usage

```python
import mypackage

# Use the example function
from mypackage.example import validate_email

is_valid = validate_email("user@example.com")
print(f"Email is valid: {is_valid}")
```

## Project Structure

```
mypackage/
├── src/mypackage/     # Source code
├── tests/            # Test files
├── docs/             # Documentation (this directory)
├── pyproject.toml    # Project configuration
├── Makefile          # Common commands
├── Makefile.dev      # Extended development commands
└── .pre-commit-config.yaml  # Git hooks
```
