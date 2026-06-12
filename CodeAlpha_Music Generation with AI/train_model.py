import pickle
import numpy as np

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, LSTM, Dropout
from tensorflow.keras.utils import to_categorical

with open("notes.pkl", "rb") as f:
    notes = pickle.load(f)

pitchnames = sorted(set(notes))

note_to_int = {
    note: number
    for number, note in enumerate(pitchnames)
}

sequence_length = 50

network_input = []
network_output = []

for i in range(len(notes) - sequence_length):
    seq_in = notes[i:i+sequence_length]
    seq_out = notes[i+sequence_length]

    network_input.append(
        [note_to_int[n] for n in seq_in]
    )

    network_output.append(
        note_to_int[seq_out]
    )

n_patterns = len(network_input)

network_input = np.reshape(
    network_input,
    (n_patterns, sequence_length, 1)
)

network_input = network_input / float(len(pitchnames))

network_output = to_categorical(network_output)

model = Sequential()

model.add(
    LSTM(
        128,
        input_shape=(network_input.shape[1], network_input.shape[2])
    )
)

model.add(Dropout(0.2))

model.add(Dense(network_output.shape[1], activation='softmax'))

model.compile(
    loss='categorical_crossentropy',
    optimizer='adam'
)

print("Training Started...")

model.fit(
    network_input,
    network_output,
    epochs=10,
    batch_size=64
)

model.save("music_model.h5")

print("Model Saved Successfully!")