
# House Price Prediction using Machine Learning

A beginner machine-learning project that predicts house prices using Multiple Linear Regression.

## Project Overview

The model uses four features:
- Area (square feet)
- Number of bedrooms
- Number of bathrooms
- House age (years)

The target is the estimated house price in Indian rupees (₹ lakhs).

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Multiple Linear Regression

## Installation

Install the required libraries:

```bash
pip install pandas scikit-learn
```

## Run the Project

```bash
python house_price_prediction.py
```

## Sample Input

```text
Enter number of houses: 5
Enter all areas: 800 1000 1200 1500 1800
Enter all bedrooms: 2 2 3 3 4
Enter all bathrooms: 1 2 2 2 3
Enter all house ages: 10 8 5 4 2
Enter all house prices: 30 40 50 65 80
```

## Model Evaluation

The project calculates:
- Mean Squared Error (MSE)
- Mean Absolute Error (MAE)
- R² Score

Note: The example uses only five manually entered sample records. These are not real market data, so the model is for learning purposes.

## Future Improvements

- Use a larger real-world housing dataset.
- Compare different regression algorithms.
- Add data visualizations.
- Build a web interface.

## Author

Prabhakar
