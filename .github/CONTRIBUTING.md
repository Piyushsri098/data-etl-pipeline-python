# Contributing to Data ETL Pipeline

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to this project.

## Code of Conduct

Please read our [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) - we are committed to providing a welcoming and inclusive environment for all contributors.

## How to Contribute

### Reporting Bugs
- Check if the bug has already been reported in Issues
- If not, create a new issue with:
  - Clear descriptive title
  - Detailed description of the bug
  - Steps to reproduce
  - Expected vs actual behavior
  - Your environment (OS, Python version, etc.)

### Suggesting Enhancements
- Use GitHub Issues to suggest features
- Provide a clear use case
- Explain the expected benefits
- Include examples if applicable

### Pull Requests
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Add or update tests as needed
5. Ensure all tests pass: `pytest tests/ -v`
6. Commit with clear messages: `git commit -m "Add [feature]: description"`
7. Push to your fork: `git push origin feature/amazing-feature`
8. Open a Pull Request with a clear description

### Development Setup
```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/data-etl-pipeline-python.git
cd data-etl-pipeline-python

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/ -v
```

### Testing
- Write tests for all new features
- Ensure all existing tests pass
- Aim for high code coverage
- Use descriptive test names

### Code Style
- Follow PEP 8 guidelines
- Use type hints where appropriate
- Write docstrings for functions and classes
- Keep lines under 100 characters when possible

### Commit Messages
- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit first line to 72 characters
- Reference issues and pull requests liberally

## Project Structure
See [FOLDER_STRUCTURE.md](../../project_documentation/FOLDER_STRUCTURE.md) for detailed information about the project organization.

## Questions?
- Check existing issues and documentation
- Review [TECHNICAL_REFERENCE.md](../../project_documentation/TECHNICAL_REFERENCE.md) for API details
- Create a new issue with your question

## License
By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing! 🎉
