# skillbridge-flux

Flux Lines animated background for SkillBridge

## Installation instructions

```sh
uv pip install skillbridge-flux
```

## Local development

Build the frontend before the first run. Streamlit loads the files in `skillbridge-flux/frontend/build`, and each `js=` / `css=` glob must match exactly one file there.

From `skillbridge-flux/frontend`:

```sh
npm install
npm run build
```

From the project root:

```sh
uv pip install -e . --force-reinstall
streamlit run example.py
```

While editing the frontend, run `npm run dev` in `skillbridge-flux/frontend`. That runs Vite in watch mode. If a glob matches more than one file, run `npm run clean` and build again.

## Usage instructions

```python
import streamlit as st

from skillbridge-flux import skillbridge-flux

value = skillbridge-flux()

st.write(value)
```

## Build a wheel

To package this component for distribution:

1. Build the frontend with Vite (from `skillbridge-flux/frontend`):

   ```sh
   npm install
   npm run build
   ```

2. Build the Python wheel using UV (from the project root):
   ```sh
   uv build
   ```

This will create a `dist/` directory containing your wheel. The wheel includes the compiled frontend from `skillbridge-flux/frontend/build`.

### Requirements

- Python >= 3.10
- Node.js >= 24 (LTS)

### Expected output

- `dist/skillbridge_flux-0.0.1-py3-none-any.whl`
- If you run `uv run --with build python -m build` (without `--wheel`), you’ll also get an sdist: `dist/skillbridge-flux-0.0.1.tar.gz`
