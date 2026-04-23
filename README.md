# Laffer Curve Simulator

A Streamlit application for simulating a stylized Laffer curve where:

- Output is given by `Y = (1 - x)^b`
- Tax revenue is given by `R = x(1 - x)^b`

## Parameters

- `b`: sensitivity of the economy to taxation; this is the only shape parameter
- `x`: tax rate

## Local run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## GitHub first, Streamlit after

Push this repository to GitHub first. Then connect the repository to Streamlit Community Cloud and choose `streamlit_app.py` as the entrypoint.
