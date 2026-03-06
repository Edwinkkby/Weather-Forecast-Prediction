import pickle

def predict(data):
    with open('linear_regression_model.pkl', 'rb') as f:
        load_model = pickle.load(f) # load the model from the file

    return load_model.predict(data)  # make predictions on the test data using the loaded model