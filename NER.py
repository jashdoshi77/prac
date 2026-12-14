import pandas as pd
import spacy

df = pd.read_csv("clinical_notes.csv")
print(df.head())
nlp = spacy.blank("en")
ruler = nlp.add_pipe("entity_ruler")
patterns =[
    {"label": "DISEASE" , "pattern": "diabetes"},
    {"label": "DISEASE", "pattern": "asthma"},
    {"label": "MEDICATION", "pattern": "metformin"},
    {"label": "MEDICATION", "pattern": "aspirin"},
    {"label": "SYMPTOM", "pattern": "fever"},
    {"label": "SYMPTOM", "pattern": "cough"}
]
ruler.add_patterns(patterns)
for note in df["Clinical_Note"]:
    doc = nlp(note.lower())e
    print(note)
    for ent in doc.ents:
        print(ent.text , ent.label_)
    print()