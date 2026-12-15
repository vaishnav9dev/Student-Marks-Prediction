# Student Marks Prediction using Linear Regression

## About the Project

This is my first Machine Learning project, built using Python and Scikit-learn.

The project uses Linear Regression to predict a student's exam marks based on the number of hours they study.

The main objective was to understand the basic Machine Learning workflow, including data preparation, model training, prediction, visualization, and evaluation.

## Technologies Used

- Python
- Pandas
- Matplotlib
- Scikit-learn

## Project Structure

- `data.py` – Creates the dataset using Pandas.
- `graph.py` – Visualizes the relationship between study hours and marks.
- `Linear.py` – Trains the Linear Regression model and makes predictions.
- `evaluation.py` – Evaluates model performance using different metrics.

## Dataset

The project uses a small sample dataset containing two columns:

- Study_Hours – Number of hours studied.
- Marks – Corresponding examination marks.

**Note:** This is a manually created sample dataset for learning purposes, not real-world student data.

## Machine Learning Concepts Learned

1. DataFrame creation using Pandas.
2. Feature and target selection.
3. Training and testing data splitting.
4. Linear Regression using Scikit-learn.
5. Model training using `fit()`.
6. Predictions using `predict()`.
7. Model evaluation using:
   - Mean Absolute Error (MAE)
   - Mean Squared Error (MSE)
   - Root Mean Squared Error (RMSE)
   - R² Score

## How to Run

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project folder:

```bash
cd Student-Marks-Prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the scripts:

```bash
python data.py
python graph.py
python Linear.py
python evaluation.py
```

## Learning Outcome

Through this project, I gained practical experience with the basic workflow of supervised machine learning and implemented my first Linear Regression model using Scikit-learn.

## Future Improvements

- Use a larger and more realistic dataset.
- Visualize the regression line and actual versus predicted values.
- Allow users to enter study hours interactively.
- Improve model evaluation using more test samples.
