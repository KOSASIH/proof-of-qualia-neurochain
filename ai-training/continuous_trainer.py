# Continuous AI Trainer: Fetches new qualia data from backend and retrains empathy model.

import requests
import time
import numpy as np
import tensorflow as tf
from empathy_trainer import generate_training_data, train_empathy_model

BACKEND_URL = "http://backend:8001"  # From env

def fetch_new_data():
    # Mock: In prod, query backend for uploaded qualia data
    response = requests.get(f"{BACKEND_URL}/qualia/recent")  # Assume endpoint exists
    if response.status_code == 200:
        return response.json()["data"]
    return generate_training_data(100)[0]  # Fallback

def retrain_model():
    X = fetch_new_data()
    y = np.random.randint(0, 2, X.shape[0])  # Mock labels
    model = tf.keras.models.load_model('empathy_model.h5')
    model.fit(X, y, epochs=5, batch_size=32)
    model.save('empathy_model.h5')
    print("Model retrained with new qualia data.")

if __name__ == "__main__":
    while True:
        retrain_model()
        time.sleep(3600)  # Retrain hourly
