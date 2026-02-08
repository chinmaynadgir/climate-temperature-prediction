# Climate Temperature Prediction

Analysis and prediction of global temperature changes under different CO2 emission scenarios, using the NorESM2 climate model data from ClimateBench. Includes a command-line tool for generating country-specific temperature projections.

## Overview

This project explores climate projections under the SSP2-4.5 "middle-of-the-road" scenario, analyzing how cumulative CO2 emissions relate to global and regional temperature changes. The analysis builds a linear regression model to predict temperature anomalies from emission data spanning 1851–2100.

## Features

- **Historical emission analysis** (1851–2014): CO2 emission trends from CMIP/CEDS data
- **Future projections** (2015–2100): SSP2-4.5 scenario temperature predictions
- **Country-level predictions**: Per-country temperature change estimates
- **CLI tool**: Command-line interface for generating predictions on demand
- **Data visualization**: Emission trends, temperature anomalies, and projection plots

## Command-Line Tool

```bash
# Predict temperature for a specific country
python predict_temperature.py --country "United States"

# Generate global predictions
python predict_temperature.py --global

# Export to CSV
python predict_temperature.py --output predictions.csv
```

## Tech Stack

- **Data Analysis**: pandas, NumPy
- **Modeling**: Linear regression with stored coefficients
- **CLI**: argparse
- **Visualization**: matplotlib
- **Data Formats**: CSV, JSON, NetCDF

## Project Structure

```
├── 01_data_exploration.ipynb        # Initial data exploration
├── 02_feature_engineering.ipynb     # Feature extraction & transformation
├── 03_model_building.ipynb          # Regression model development
├── 04_climate_projections.ipynb     # Full projection analysis
├── 05_co2_emission_analysis.ipynb   # CO2 emission deep-dive
├── predict_temperature.py           # CLI prediction tool
├── regression_coefficients.json     # Trained model coefficients
├── public/
│   └── CO2_emissions/               # Historical & projected CO2 data
└── README.md
```

## Data Sources

- [ClimateBench](https://github.com/duncanwp/ClimateBench) — NorESM2 climate model outputs
- [CMIP/CEDS](https://esgf-node.llnl.gov/) — Historical CO2 emission inventories
- [SSP2-4.5 Scenario](https://tntcat.iiasa.ac.at/SspDb/) — Future emission projections

## Getting Started

```bash
pip install pandas numpy matplotlib
jupyter notebook 01_data_exploration.ipynb
```
