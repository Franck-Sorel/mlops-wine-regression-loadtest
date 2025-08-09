import pickle

def load_model(model_path='models/model.pkl'):
    """
    Loads the trained model from a file.
    """
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    return model

def make_prediction(model, features):
    """
    Makes a prediction using the loaded model.
    """
    # In a real application, you would preprocess the features
    # to match the format expected by the model.
    prediction = model.predict(features)
    return prediction

if __name__ == '__main__':
    # This is an example of how to use the prediction script.
    # In a real application, this would be called by the API.

    # Load the model
    try:
        model = load_model()
        print("Model loaded successfully.")
    except FileNotFoundError:
        print("Model file not found. Please train the model first by running train.py")
        exit()


    # Create dummy features for prediction
    # In a real scenario, these would come from the API request.
    dummy_features = [[7.4, 0.7]]

    prediction = make_prediction(model, dummy_features)
    print(f"Prediction for features {dummy_features}: {prediction}")
