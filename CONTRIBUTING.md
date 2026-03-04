# Contributing to MCP Toolkit

Thanks for your interest in contributing!

## Getting Started

1. Fork the repo
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/mcp-toolkit.git`
3. Install dev dependencies: `pip install -e ".[dev]"`
4. Create a branch: `git checkout -b my-feature`
5. Make your changes
6. Run tests: `pytest`
7. Run linter: `ruff check src/ tests/`
8. Commit and push
9. Open a Pull Request

## Guidelines

- Write tests for new features
- Keep the CLI commands intuitive and well-documented
- Follow existing patterns (scaffold → validate → inspect progression)
- Update docs if needed

## Roadmap

- **v0.1:** scaffold + validate (current)
- **v0.2:** inspect (connect to running server, list tools)
- **v0.3:** test harness (send tool calls, assert responses)

## Reporting Issues

Use GitHub Issues. Include:
- What you expected
- What happened
- Steps to reproduce
- Python version and OS
