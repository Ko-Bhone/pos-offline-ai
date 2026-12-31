# Offline POS AI Toolkit

A modular, offline-first AI toolkit for
React Native Point of Sale (POS) applications.

## Objectives

- Offline inference
- No mandatory paid AI APIs
- Modular feature development
- Independent SDK distribution
- Lightweight mobile deployment
- Maintainable and extensible architecture

## Feature Status

| Feature | Status |
|---|---|
| Myanmar & Text Normalization | SDK available |
| Smart Product Search | Planned |
| Semantic Search | Planned |
| Sales Forecasting | Planned |
| Stock-out Prediction | Planned |
| Overstock Detection | Planned |
| Product Recommendation | Planned |

React Native production integration is pending.

## Technology Stack

- Python 3.12
- JavaScript
- Node.js and npm
- Pytest
- Ruff
- Git and GitHub

## Project Structure

```text
src/          Python feature implementations
sdk/          JavaScript SDK packages
tests/        Python tests and shared fixtures
benchmarks/   Performance evaluation
examples/     Usage demonstrations
scripts/      Development utilities
docs/         Technical documentation
```

## Python Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Run Python Tests

```bash
python -m pytest -q
```

## Run JavaScript Tests

```bash
npm --prefix sdk/javascript/text-normalization test
```

## Run Normalization Demo

```bash
python examples/demo_text_normalization.py
```

## Run Benchmark

```bash
python benchmarks/benchmark_normalization.py
```

## Build JavaScript SDK

```bash
cd sdk/javascript/text-normalization
npm pack
```

## Offline Deployment

Python is used for development, experimentation,
and reference implementations.

JavaScript SDK packages are intended for
on-device React Native execution.

The text normalization SDK requires no
backend server or internet connection at runtime.

## Feature Development

See [Feature Development Guide](docs/FEATURE_DEVELOPMENT.md).

## Current Limitations

- Real POS data validation is pending.
- React Native device testing is pending.
- Zawgyi conversion is not implemented.
- Future ML/DL features require separate
  model and runtime evaluation.