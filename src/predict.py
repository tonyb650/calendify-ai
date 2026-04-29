from pathlib import Path

import numpy as np
from tensorflow.keras.models import load_model

MODEL_PATH = Path(__file__).resolve().parent.parent / "model" / "calendar_model.keras"

model = load_model(MODEL_PATH, compile=False)

# Sample 21-slot calendar: 0 = empty, 1 = immovable, 2+ = movable task IDs
sample_input = np.array(
    [[3, 0, 1, 3, 1, 3, 5, 1, 1, 5, 5, 6, 7, 0, 0, 0, 0, 0, 0, 0, 0]]
)

predictions = model.predict(sample_input)
predicted_ids = np.argmax(predictions, axis=-1)
print("Input calendar:    ", sample_input[0].tolist())
print("Predicted calendar:", predicted_ids[0].tolist())
