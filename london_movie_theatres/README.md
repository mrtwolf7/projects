# London independent cinemas guide

Discover London through its independent cinemas: what's on, where, and which
films match your Letterboxd watchlist.

Current status: Prince Charles Cinema scraper (source: `/next-7-days/`).

## Requirements

Python **3.10 or newer** (the code uses `str | None` type hints and `zoneinfo`).
Old systems often ship Python 3.6, which will not work. The setup below
installs a modern Python locally without touching the system one.

## Setup

### Option A: uv (recommended, no sudo needed)

```bash
# 1. install uv
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env        # or open a new terminal

# 2. from the project folder, create an environment with Python 3.12
uv venv --python 3.12
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# 3. check the version, then install dependencies
python --version                   # should print 3.12.x
uv pip install -r requirements.txt pytest
```

### Option B: Miniforge (if curl or uv is not available)

```bash
wget https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-Linux-x86_64.sh
bash Miniforge3-Linux-x86_64.sh
# open a new terminal, then:
conda create -n cinemas python=3.12
conda activate cinemas
pip install -r requirements.txt pytest
```

### Option C: system Python is already 3.10+

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt pytest
```

Every new terminal session: activate the environment again
(`source .venv/bin/activate` or `conda activate cinemas`).

## Usage

Run all commands from the project root (the folder containing `scrapers/`).

```bash
python -m scrapers.prince_charles --save   # save the real HTML as a test fixture
python -m scrapers.prince_charles          # print the week's screenings
python build.py                            # write data/screenings.json
python -m pytest                           # run tests
```

## Troubleshooting

- `Could not find a version that satisfies the requirement httpx>=0.27`:
  your Python is too old. Use one of the setups above.
- `Couldn't find the 'Schedule:' heading`: the cinema changed its page layout.
  Re-run `--save` and update the parser in `scrapers/prince_charles.py`.
