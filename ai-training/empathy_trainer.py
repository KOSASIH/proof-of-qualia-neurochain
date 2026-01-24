import tensorflow as tf
import numpy as np
from simulations.qualia_simulator import simulate_bci_data

def generate_training_data(num_samples=1000):
    # Simulate data: features = BCI waves, labels = emotions (0=joy, 1=sadness)
    X = []
    y = []
    for _ in range(num_samples):
        data = simulate_bci_data("user")
        emotion = random.choice([0, 1])  # Random label for demo
        X.append(np.array(data).flatten())
        y.append(emotion)
    return np.array(X), np.array(y)

def train_empathy_model():
    X, y = generate_training_data()
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(64, activation='relu', input_shape=(X.shape[1],)),
        tf.keras.layers.Dense(1, activation='sigmoid')
    ])
    model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    model.fit(X, y, epochs=10, batch_size=32)
    model.save('empathy_model.h5')
    print("Empathy model trained and saved.")

if __name__ == "__main__":
    train_empathy_model()
