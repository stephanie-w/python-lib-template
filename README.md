# MyPackage

A Python package template with modern development tools.

## Features

- **Modern tooling**: Uses `uv` for fast dependency management
- **Code quality**: `ruff` for linting and formatting, `mypy` for type checking
- **Testing**: `pytest` with coverage reporting
- **Pre-commit hooks**: Automated code quality checks
- **Comprehensive Makefiles**: Easy development commands
- **Best practices**: Follows Python packaging standards

## Quick Start

### Prerequisites

- Python 3.13 or later
- [uv](https://github.com/astral-sh/uv) installed

### Installation

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd mypackage
   ```

2. Install dependencies:

   ```bash
   make install
   ```

3. Install pre-commit hooks:

   ```bash
   make pre-commit-install
   ```

## Development

### Project Structure

```
mypackage/
├── src/mypackage/     # Source code
├── tests/            # Test files
├── docs/             # Documentation
├── pyproject.toml    # Project configuration
├── Makefile          # Common commands
├── Makefile.dev      # Extended development commands
└── .pre-commit-config.yaml  # Git hooks
```

### Common Commands

```bash
# Install dependencies
make install

# Run tests
make test

# Run tests with coverage
make test-cov

# Lint code
make lint

# Format code
make format

# Type check
make typecheck

# Run all checks (CI)
make ci-check

# Clean build artifacts
make clean

# Build package
make build
```

### Development Commands

```bash
# Start development shell
make dev-shell

# Watch for changes and run tests
make watch

# Build documentation
make docs

# Serve documentation locally
make docs-serve

# Update dependencies
make dependencies-update

# Run security checks
make security-check

# Run benchmarks
make bench
```

### Pre-commit Hooks

The project uses pre-commit hooks to ensure code quality. Hooks run automatically on `git commit` and check:

- Code formatting with `ruff`
- Linting with `ruff`
- Type checking with `mypy`
- Security scanning with `bandit`
- Spell checking with `codespell`
- And more...

To manually run all hooks:

```bash
make pre-commit
```

## Configuration

### pyproject.toml

The `pyproject.toml` file contains all project configuration:

- **Project metadata**: Name, version, dependencies
- **Build system**: Uses `hatchling`
- **Tool configurations**: `ruff`, `mypy`, `pytest`, `coverage`
- **Development dependencies**: Separated into `dev` and `docs` extras

### Makefiles

- `Makefile`: Common development commands
- `Makefile.dev`: Extended development commands for advanced workflows

### .pre-commit-config.yaml

Defines git hooks for automated code quality checks. Includes:

- `ruff` for linting and formatting
- `mypy` for type checking
- `pre-commit-hooks` for general code quality
- `bandit` for security scanning
- `codespell` for spell checking

## Testing

Tests are located in the `tests/` directory and use `pytest`.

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

### Test Structure

- Use `test_*.py` naming convention
- Mark slow tests with `@pytest.mark.slow`
- Use fixtures for test setup
- Follow Arrange-Act-Assert pattern

## Type Checking

The project uses `mypy` with strict settings:

```bash
make typecheck
```

Type checking runs on all source files but excludes test files from strict checking.

## Code Quality

### Linting and Formatting

```bash
# Check linting
make lint

# Format code
make format

# Check formatting without changes
make format-check
```

Uses `ruff` with comprehensive rule sets including:

- `E` (pycodestyle errors)
- `W` (pycodestyle warnings)
- `F` (pyflakes)
- `I` (isort)
- `B` (flake8-bugbear)
- And more...

### Security

```bash
make security-check
```

Uses `bandit` to scan for security vulnerabilities.

## Building and Publishing

### Building

```bash
make build
```

Builds the package using `uv build`.

### Publishing

```bash
make publish
```

Publishes to the artifactory using `uv publish`.

### Version Management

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

## Documentation

### Building Documentation

```bash
make docs
```

### Serving Documentation Locally

```bash
make docs-serve
```

Documentation uses `mkdocs` with the `material` theme.

## Dependencies

### Production Dependencies

Listed in `pyproject.toml` under `[project.dependencies]`.

### Development Dependencies

Listed in `pyproject.toml` under `[project.optional-dependencies.dev]`.

### Documentation Dependencies

Listed in `pyproject.toml` under `[project.optional-dependencies.docs]`.

### Updating Dependencies

```bash
# Update all dependencies
make dependencies-update-all

# Update specific dependencies
uv lock --upgrade-package <package-name>
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run `make ci-check` to ensure all checks pass
5. Commit your changes with a descriptive message
6. Push to your fork
7. Create a pull request

## License

MIT License - see LICENSE file for details.
