import json
import spacy

# Load SpaCy RoBERTa Transformer NER model
nlp = spacy.load("en_core_web_trf")

# Allowed entity labels only (after removing unwanted ones)
ENTITY_LABELS = [
    "PERSON", "FAC", "ORG", "GPE", "PRODUCT",
    "LAW", "DATE", "TIME", "MONEY"
]

# Map SpaCy labels → short labels
LABEL_MAP = {
    "PERSON": "PER",
    "FAC": "FAC",
    "ORG": "ORG",
    "GPE": "GPE",
    "PRODUCT": "PRODUCT",
    "LAW": "LAW",
    "DATE": "DATE",
    "TIME": "TIME",
    "MONEY": "MONEY"
}

def extract_entities_grouped(text):
    doc = nlp(text)

    # Dictionary with only allowed labels
    grouped = { LABEL_MAP[label]: [] for label in ENTITY_LABELS }

    # Extract only allowed entities
    for ent in doc.ents:
        label = ent.label_
        if label in LABEL_MAP:
            short_label = LABEL_MAP[label]
            grouped[short_label].append(ent.text)

    return grouped


def process_articles(input_json_path, output_json_path):
    with open(input_json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    output = []

    for item in data:
        url = item.get("url", "")
        content = item.get("content", "")

        entities_grouped = extract_entities_grouped(content)

        output.append({
            "url": url,
            "entities": entities_grouped,
            "description": content[:100]
        })

    with open(output_json_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=4, ensure_ascii=False)

    print("✔ DONE →", output_json_path)


input_json = "economic_times.json"
output_json = "economic_times1_output.json"

process_articles(input_json, output_json)
#can we add new entity to existing model
#gemini -getting relationship 
#