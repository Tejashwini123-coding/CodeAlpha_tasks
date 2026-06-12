from music21 import converter
import pickle

midi = converter.parse("music_dataset/mz_311_1.mid")

notes = []

for element in midi.recurse():
    if element.__class__.__name__ == "Note":
        notes.append(str(element.pitch))

print("Total Notes:", len(notes))

with open("notes.pkl", "wb") as f:
    pickle.dump(notes, f)