from music21 import stream, note

generated_notes = ['C4', 'E4', 'G4', 'A4', 'C5']

music_stream = stream.Stream()

for n in generated_notes:
    music_stream.append(note.Note(n))

music_stream.write('midi', fp='generated_music.mid')

print("MIDI file saved successfully!")