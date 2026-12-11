# Bengaluru House Price Prediction

An end-to-end learning project for estimating Bengaluru home prices from built-up area, BHK, bathrooms, and locality. It includes the original Jupyter notebook, source dataset, trained estimator, and a Streamlit interface.

## Preview

Run the Streamlit app locally and enter property details to see an estimated price in lakh rupees and crore rupees.

## Project structure

```text
Bangalore_House_price_prediction/
├── streamlit_app.py
├── requirements.txt
├── columns.json
├── Bangalore_house_price_model.pkl
├── Project 1 (House Price prediction).ipynb
├── datasets/
│   └── Bengaluru_House_Data.csv.gz
└── Images/
    └── project figures are added with the notebook cleanup
```

## Run the app on Windows

Open PowerShell in this project folder and run:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Streamlit prints a local address, usually **http://localhost:8501**. Open it in a browser. To stop the server, return to PowerShell and press **Ctrl+C**.

If you already use a Python environment with the listed packages, skip the first three commands and run the final command.

## Run the notebook

Install the requirements above, start Jupyter with `python -m pip install notebook` if needed, then open `Project 1 (House Price prediction).ipynb`. Run it from this project folder so the relative dataset path works.

## Model workflow

1. Load the compressed Bengaluru listings CSV.
2. Remove unused fields and records with missing values.
3. Convert area ranges to numeric values and derive the BHK feature.
4. Group infrequent localities and apply the notebook's outlier filters.
5. One-hot encode locality and train a linear regression model.
6. Save the estimator as `Bangalore_house_price_model.pkl` and the feature schema as `columns.json`.
7. The Streamlit app builds a one-row input in the saved feature order and shows the model estimate.

## Important limitations

- The dataset is historical and may not reflect current prices.
- The notebook's preprocessing removes outliers using hand-selected rules, which can discard valid unusual homes.
- A linear model cannot represent every nonlinear price pattern.
- The location list and predictions are limited to the training coverage.
- The saved model does not provide uncertainty bounds; the displayed estimate is not a valuation or financial recommendation.
- The pickle file must be loaded only from a trusted source.

## Files

- `Project 1 (House Price prediction).ipynb`: exploratory analysis, feature preparation, model training, and evaluation steps.
- `datasets/Bengaluru_House_Data.csv.gz`: source data used by the notebook.
- `Bangalore_house_price_model.pkl`: trained model used by the app.
- `columns.json`: input schema expected by the saved model.
- `streamlit_app.py`: interactive predictor.


