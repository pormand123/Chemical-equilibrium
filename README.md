# Gaseq-like equilibrium calculator

    pip install -r requirements.txt
    python main.py
    pip install pytest && python -m pytest

Units are SI, mass based (J/kg), molecular weight in kg/kmol.

- `cp` and `gamma` are frozen values, not equilibrium (reacting) values.
- `gri30.yaml` covers small-hydrocarbon/H2 combustion. For heavier fuels, supply
  another Cantera YAML mechanism that contains the species.
- SP keeps the reactants' entropy. Starting from cold reactants it can give a
  temperature below the data range; check `warnings`.

UI:

    streamlit run ui/app_streamlit.py
