# Development Guide

This guide covers the development workflow, tools, and best practices for working on MyPackage.

## Development Environment Setup

### Prerequisites

- Python 3.13 or later
- [uv](https://github.com/astral-sh/uv) (recommended) or pip

### Initial Setup

1. Clone the repository:

```bash
git clone https://github.com/username/mypackage
cd mypackage
```

2. Install development dependencies:

```bash
make install-dev
```

3. Install pre-commit hooks:

```bash
make pre-commit-install
```

### Development Shell

Start a development shell with all dependencies available:

```bash
make dev-shell
```

## Development Workflow

### Code Quality Tools

The project uses several tools to maintain code quality:

#### Linting and Formatting (ruff)

```bash
# Check linting
make lint

# Format code
make format

# Check formatting without changes
make format-check
```

#### Type Checking (mypy)

```bash
make typecheck
```

#### Pre-commit Hooks

Pre-commit hooks run automatically on `git commit`:

```bash
# Run pre-commit on all files
make pre-commit

# Update pre-commit hooks
make pre-commit-update
```

### Testing

#### Running Tests

```bash
# Run all tests
make test

# Run tests with coverage
make test-cov

# Run fast tests (skip slow markers)
make test-fast

# Run specific test file
uv run pytest tests/test_example.py -v
```

#### Test Structure

- Tests are located in the `tests/` directory
- Use `test_*.py` naming convention
- Follow Arrange-Act-Assert pattern
- Mark slow tests with `@pytest.mark.slow`

#### Coverage Requirements

- Minimum coverage: 72%
- Coverage reports: `make test-cov` generates HTML report in `htmlcov/`

### Development Commands

#### Watching for Changes

```bash
# Watch all Python files and run tests on changes
make watch

# Watch only test files
make watch-tests
```

#### Documentation

```bash
# Build documentation
make docs

# Serve documentation locally
make docs-serve
```

#### Security

```bash
# Run security checks
make security-check

# Audit dependencies
make audit
```

## Code Standards

### Python Version

- Target Python 3.13+
- Use type hints for all functions
- Follow PEP 8 with ruff configuration

### Type Hints

All functions must have complete type annotations:

```python
def function_name(param: type) -> return_type:
    """Function docstring."""
    # Implementation
```

### Docstrings

Use Google-style docstrings with examples:

```python
def validate_email(email: str) -> bool:
    """Validate email address format.

    Args:
        email: Email address to validate

    Returns:
        True if email is valid, False otherwise

    Raises:
        ValueError: If email is empty or None

    Examples:
        >>> validate_email("user@example.com")
        True
        >>> validate_email("invalid-email")
        False
    """
```

### Error Handling

- Use `ValueError` for input validation errors
- Provide descriptive error messages
- Validate inputs at function boundaries

### Import Organization

Imports are automatically organized by ruff/isort:

1. Standard library imports
2. Third-party imports
3. Local application imports

## Building and Publishing

### Building the Package

```bash
make build
```

### Publishing

```bash
make publish
```

### Version Management

Version is managed in `src/mypackage/__about__.py`:

```bash
# Bump patch version
make release-patch

# Bump minor version
make release-minor

# Bump major version
make release-major
```

## Continuous Integration

The `ci-check` target runs all checks:

```bash
make ci-check
```

This runs:
- Format checking
- Linting
- Type checking
- Tests
- Security checks

## Debugging

### Using ipdb

The project includes `ipdb` for debugging:

```python
import ipdb; ipdb.set_trace()
```

### Profiling

```bash
# Run profiling
make profile

# Run memory profiling
make profile-memory
```

### Benchmarks

```bash
# Run benchmarks
make bench

# Compare benchmark results
make bench-compare
```

## Dependencies

### Updating Dependencies

```bash
# Update all dependencies to latest compatible versions
make dependencies-update

# Update all dependencies to latest versions
make dependencies-update-all
```

### Dependency Groups

- **Production**: `pyproject.toml` `[project.dependencies]`
- **Development**: `[project.optional-dependencies.dev]`
- **Documentation**: `[project.optional-dependencies.docs]`

## Common Issues

### Pre-commit Hooks Failing

If pre-commit hooks fail:

1. Fix the issues manually
2. Run `make pre-commit` to see all errors
3. Commit again once all checks pass

### Type Checking Errors

If mypy reports errors:

1. Check type hints are complete
2. Ensure all functions have return type annotations
3. Use `# type: ignore` sparingly and with comments

### Test Failures

If tests fail:

1. Run `make test` to see detailed output
2. Check coverage with `make test-cov`
3. Ensure new code has adequate test coverage
