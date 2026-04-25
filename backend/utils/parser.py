import spacy 
nlp = spacy.load("en_core_web_sm") 

def extract_skills(text): 
    return list(set([t.text for t in nlp(text) if t.pos_ in ["NOUN","PROPN"]])) 
