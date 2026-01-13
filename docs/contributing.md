# Contributing

Thank you for your interest in contributing to MyPackage! This document provides guidelines and instructions for contributing.

## Code of Conduct

Please be respectful and considerate of others when contributing to this project.

## How to Contribute

### 1. Reporting Issues

If you find a bug or have a feature request:

1. Check if the issue already exists in the GitHub Issues
2. If not, create a new issue with:
   - Clear description of the problem or feature
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Environment details (Python version, OS, etc.)

### 2. Submitting Changes

#### Fork and Clone

1. Fork the repository on GitHub
2. Clone your fork locally:

```bash
git clone https://github.com/your-username/mypackage
cd mypackage
```

#### Create a Branch

Create a feature branch for your changes:

```bash
git checkout -b feature/your-feature-name
```

#### Make Changes

1. Make your changes following the [code standards](development.md#code-standards)
2. Add tests for new functionality
3. Update documentation if needed

#### Run Checks

Before committing, run all checks:

```bash
make ci-check
```

This ensures:
- Code formatting is correct
- Linting passes
- Type checking passes
- Tests pass
- Security checks pass

#### Commit Changes

Commit your changes with a descriptive message:

```bash
git add .
git commit -m "Add feature: description of changes"
```

Follow conventional commit messages:
- `feat:` for new features
- `fix:` for bug fixes
- `docs:` for documentation changes
- `test:` for test changes
- `refactor:` for code refactoring
- `style:` for formatting changes
- `chore:` for maintenance tasks

#### Push and Create Pull Request

1. Push your branch:

```bash
git push origin feature/your-feature-name
```

2. Create a Pull Request on GitHub:
   - Provide a clear description of changes
   - Reference any related issues
   - Ensure all CI checks pass

## Development Standards

### Code Quality

All contributions must:

1. Pass `make ci-check` (formatting, linting, type checking, tests)
2. Maintain test coverage ≥72%
3. Include type hints for all functions
4. Follow existing code patterns and conventions

### Testing Requirements

- New features require tests
- Bug fixes require tests that reproduce the issue
- Tests should be fast and focused
- Use appropriate pytest markers (`@pytest.mark.slow`, etc.)

### Documentation

- Update relevant documentation
- Add docstrings for new functions/classes
- Include examples in docstrings
- Update API reference if API changes

### Pull Request Review Process

1. **Automated Checks**: CI must pass
2. **Code Review**: At least one maintainer must approve
3. **Merge**: Once approved, a maintainer will merge

## Setting Up Development Environment

See the [Development Guide](development.md) for detailed setup instructions.

## Project Structure

```
mypackage/
├── src/mypackage/          # Source code
│   ├── __init__.py        # Package initialization
│   ├── __about__.py       # Version management
│   ├── example.py         # Example module
│   └── main.py           # CLI entry point
├── tests/                 # Test files
├── docs/                  # Documentation
├── pyproject.toml        # Project configuration
├── Makefile              # Common commands
└── .pre-commit-config.yaml # Git hooks
```

## Release Process

Releases are managed by maintainers:

1. Version bump (patch/minor/major)
2. Update changelog
3. Create release tag
4. Build and publish package
5. Update documentation

## Getting Help

- Check the [documentation](index.md)
- Search existing issues
- Ask questions in discussions (if enabled)

## License

By contributing, you agree that your contributions will be licensed under the project's MIT License.
