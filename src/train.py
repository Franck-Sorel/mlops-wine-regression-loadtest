import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle
import os

def train_model():
    """
    This function trains a simple linear regression model on a dummy dataset
    and saves the model to a file.
    """
    print("Training model...")

    # In a real application, you would load your dataset here.
    # For example:
    # df = pd.read_csv('data/winequality-red.csv', sep=';')

    # For this example, we create a dummy dataset.
    data = {'fixed_acidity': [7.4, 7.8, 7.8], 'volatile_acidity': [0.7, 0.88, 0.76], 'quality': [5, 5, 5]}
    df = pd.DataFrame(data)

    X = df[['fixed_acidity', 'volatile_acidity']]
    y = df['quality']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = LinearRegression()
    model.fit(X_train, y_train)

    print(f"Model score: {model.score(X_test, y_test)}")

    # Save the model
    if not os.path.exists('models'):
        os.makedirs('models')

    with open('models/model.pkl', 'wb') as f:
        pickle.dump(model, f)

    print("Model training complete. Model saved to models/model.pkl")

if __name__ == '__main__':
    train_model()
