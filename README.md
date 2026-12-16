<div align="center">

# Grade-o-Matic

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=fff)](https://python.org)
[![uv](https://img.shields.io/badge/uv-261230.svg?logo=uv&logoColor=#de5fe9)](https://docs.astral.sh/uv)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Pytest](https://img.shields.io/badge/Pytest-fff?logo=pytest&logoColor=000)](https://docs.pytest.org)

Auto grader written in Python. Grade-o-Matic takes in images of completed math work and outputs the the score - making this grade-o-matic!

</div>

## Running Locally

### Prerequisites

Ensure that you have [python](https://python.org) and [uv](https://docs.astral.sh/uv/) installed.

### Install

1. Clone the repo
```sh
git clone https://github.com/blaze34536/grade-o-matic.git GOM && cd GOM
```

2. Install the dependencies
```sh
uv sync
```

3. Run it
```sh
uv run gom
```