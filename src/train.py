import json
from pathlib import Path

import numpy as np
import tensorflow as tf
from tensorflow.keras import Input, Model, layers
from tensorflow.keras import backend as K

from generate_training_data import training_data

MODEL_DIR = Path(__file__).resolve().parent.parent / "model"
MODEL_DIR.mkdir(exist_ok=True)

# Get training data
event_input_data, label_data = training_data()


# 1) Inputs + Embedding (same as before)
event_input = Input(shape=(21,), dtype='int32')                      # (None, 21)
x = layers.Embedding(input_dim=20, output_dim=16)(event_input)       # (None, 21, 16)

# 2) Positional Encoding (optional but recommended)
positions = tf.range(start=0, limit=21, delta=1)
pos_emb   = layers.Embedding(input_dim=21, output_dim=16)(positions)  # (21, 16)
x        += tf.expand_dims(pos_emb, axis=0)                           # broadcast to (None,21,16)

# 3) Self-Attention Block
attn_out = layers.MultiHeadAttention(num_heads=4, key_dim=16)(x, x)  # (None, 21, 16)
x        = layers.Add()([x, attn_out])                               # residual
x        = layers.LayerNormalization()(x)

# 4) Feed-Forward within Transformer block
ffn      = layers.Dense(64, activation='relu')(x)
ffn      = layers.Dense(16)(ffn)
x        = layers.Add()([x, ffn])                                    # residual
x        = layers.LayerNormalization()(x)

# 5) (Optionally) continue with your RepeatVector/Concat of start/end, etc

# 6) Output
output   = layers.Dense(20, activation='softmax')(x)  # (None,21,20)

model = Model(event_input, output)



from sklearn.utils.class_weight import compute_class_weight

def focal_loss(gamma=2.0, alpha=None):
    def loss(y_true, y_pred):
        y_true = tf.one_hot(tf.cast(y_true, tf.int32), depth=tf.shape(y_pred)[-1])
        epsilon = K.epsilon()
        y_pred = tf.clip_by_value(y_pred, epsilon, 1. - epsilon)
        
        cross_entropy = -y_true * tf.math.log(y_pred)
        weights = tf.pow(1 - y_pred, gamma)

        if alpha is not None:
            alpha_tensor = tf.reshape(alpha, [1, 1, -1])  # reshape for broadcast if needed
            weights *= y_true * alpha_tensor

        loss = weights * cross_entropy
        return tf.reduce_sum(loss, axis=-1)
    return loss

y_array = np.array(label_data)
y_flat = y_array.flatten()


lr_schedule = tf.keras.optimizers.schedules.ExponentialDecay(
    initial_learning_rate=1e-3,
    decay_steps=1000,
    decay_rate=0.9
)


optimizer = tf.keras.optimizers.Adam(learning_rate=lr_schedule)

# Compute weights as usual
class_weights = compute_class_weight('balanced', classes=np.unique(y_flat), y=y_flat)

# Reduce class 11 weight
# class_weights[0] *= .1  # same as class 0


alpha = tf.constant(class_weights, dtype=tf.float32)

model.compile(
    optimizer=optimizer,
    loss=focal_loss(gamma=2.0, alpha=alpha),  # alpha has all weights set equal
    metrics=['accuracy']
)

print("Training model...")
model.fit(
    np.array(event_input_data),#, np.array(start_time_data),np.array(end_time_data)],
    np.array(label_data),
    epochs=10,
    batch_size=32
)
print("Original weights:", compute_class_weight('balanced', classes=np.unique(y_flat), y=y_flat))
print("Adjusted weights:", class_weights)

print("Training complete.")

model.save(MODEL_DIR / "calendar_model.keras")

weights = model.get_weights()
weights_as_lists = [w.tolist() for w in weights]
with open(MODEL_DIR / "weights.json", "w") as f:
    json.dump(weights_as_lists, f)


predict_event_input_data = np.array([[ 2, 3, 0, 0,0,4, 4, 1, 1, 5, 6, 0,0,8, 10, 10, 11, 11, 11, 12,0]])    # shape: (1, 21)
# predict_start_time_data = np.array([[18]])                           # shape: (1, 1)
# predict_end_time_data = np.array([[34]])                             # shape: (1, 1)


input_dict = [predict_event_input_data]#,predict_start_time_data,predict_end_time_data ]

predictions = model.predict(predict_event_input_data)
predicted_event_ids = np.argmax(predictions, axis=-1)
print("Predicted event IDs:", predicted_event_ids)