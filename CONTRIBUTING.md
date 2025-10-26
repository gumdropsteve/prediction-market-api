# Contributing to Polymarket NL Bot

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/yourusername/polymarket-nl-bot.git
   cd polymarket-nl-bot
   ```
3. **Create a branch** for your changes:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment:**
   ```bash
   cp .env.example .env
   # Add your ANTHROPIC_API_KEY for testing
   ```

3. **Test in dry-run mode:**
   ```bash
   cd src
   python3.11 main.py
   ```

## Code Style

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and concise
- Add type hints where appropriate

## Testing

Before submitting a PR:

1. **Test your changes in dry-run mode:**
   ```bash
   python3.11 test_dry_run.py
   ```

2. **Test with real data** (if applicable):
   - Only test with small amounts
   - Never commit real credentials

3. **Check for errors:**
   - No Python exceptions
   - Clear error messages
   - Graceful failure handling

## Pull Request Process

1. **Update documentation** if you've changed functionality
2. **Add comments** explaining complex logic
3. **Update README.md** if you've added features
4. **Create a clear PR description:**
   - What problem does it solve?
   - How did you test it?
   - Any breaking changes?

5. **Submit the PR** and wait for review

## What to Contribute

### High Priority
- **Bug fixes** - Always welcome!
- **Documentation improvements** - Help others understand the code
- **Test coverage** - Add unit tests
- **Performance improvements** - Make it faster
- **Security improvements** - Keep users safe

### Feature Ideas
- Support for more sports/market types
- Better market matching algorithms
- Order book analysis and smart pricing
- Portfolio tracking
- Multi-market parlays
- Web UI or Discord bot interface
- Risk management features

### Not Accepted
- Features that bypass safety confirmations
- Features that encourage reckless betting
- Credential harvesting or malicious code
- Breaking changes without discussion

## Code of Conduct

### Be Respectful
- Use welcoming and inclusive language
- Respect differing viewpoints
- Accept constructive criticism gracefully

### Be Responsible
- Don't encourage gambling addiction
- Include appropriate warnings
- Prioritize user safety
- Never commit secrets or credentials

## Security Issues

**DO NOT** open public issues for security vulnerabilities. Instead:

1. Email the maintainers directly (see README)
2. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

## Questions?

- Open a GitHub Discussion for general questions
- Open an Issue for bugs
- Open an Issue for feature requests

Thank you for making Polymarket NL Bot better! 🎉
