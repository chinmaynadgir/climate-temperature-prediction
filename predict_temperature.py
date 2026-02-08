import argparse
import pandas as pd
import numpy as np
import json

def load_coefficients(coef_file='regression_coefficients.json'):
    with open(coef_file, 'r') as f:
        return json.load(f)

def predict_temperature(country, cumulative_co2, coefficients):
    country = country.strip().lower()
    if country == 'global':
        coef = coefficients['global']['coefficient']
        intercept = coefficients['global']['intercept']
    else:
        country_keys = {k.lower(): k for k in coefficients['countries'].keys()}
        if country in country_keys:
            orig_key = country_keys[country]
            coef = coefficients['countries'][orig_key]['coefficient']
            intercept = coefficients['countries'][orig_key]['intercept']
        else:
            raise ValueError(f"Country '{country}' not found. Available: {list(coefficients['countries'].keys())}")

    return coef * cumulative_co2 + intercept

def main():
    parser = argparse.ArgumentParser(description='Predict temperature change based on cumulative CO2 emissions')
    parser.add_argument('--country', type=str, required=True, 
                        help='Country name or "global" for global mean')
    parser.add_argument('--co2', type=float, required=True,
                        help='Cumulative CO2 emissions in GtC')
    parser.add_argument('--output', type=str, default=None,
                        help='Output CSV file path (optional)')
    parser.add_argument('--coef_file', type=str, default='regression_coefficients.json',
                        help='Path to coefficients file')

    args = parser.parse_args()

    coefficients = load_coefficients(args.coef_file)

    try:
        temp_change = predict_temperature(args.country, args.co2, coefficients)
        print(f"Predicted temperature change for {args.country}: {temp_change:.4f}°C")

        if args.output:
            result_df = pd.DataFrame({
                'country': [args.country],
                'cumulative_co2_gtc': [args.co2],
                'predicted_temp_change_c': [temp_change]
            })
            result_df.to_csv(args.output, index=False)
            print(f"Results saved to {args.output}")

    except ValueError as e:
        print(f"Error: {e}")
        return 1

    return 0

if __name__ == '__main__':
    main()
