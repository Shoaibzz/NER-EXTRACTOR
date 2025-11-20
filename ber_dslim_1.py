from transformers import AutoTokenizer, AutoModelForTokenClassification, pipeline

# Load a model with full entity support
model_name = "dslim/bert-large-NER"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForTokenClassification.from_pretrained(model_name)

# Disable aggregation
nlp = pipeline("ner", model=model, tokenizer=tokenizer, aggregation_strategy=None)

example = """Donald Trump offers a fair trade deal and promises to reduce India’s tariffs after recent tensions.
PM Modi expresses grief over the Delhi blast, while Amit Shah reviews security measures.
The terror angle in the Delhi blast is not ruled out; PM Modi has been briefed, and Home Minister Amit Shah has called the NIA.
Locals recall shock and panic after the explosion, saying they had never heard such a blast before.
A car blast near Delhi’s Red Fort has left eight dead and several injured, putting the city on high alert.
PM Modi’s Bhutan visit turns spiritual as Prime Minister Tobgay calls him a brother, and the nation awaits a global prayer.
A Pulwama-based doctor named Hector has been linked to the Delhi blast; Rajnath Singh vows swift justice at the Defence Dialogue.
PM Modi leaves for Bhutan to attend the Fourth King’s 70th birthday, saying bilateral ties will grow stronger.
Investigators probe a Pulwama link to the Delhi blast as the doctor’s car leads to a chilling terror trail, with the face of a suspect revealed.
Sergio Gor takes oath as the US Envoy to India, and Donald Trump says he will strengthen ties with Delhi.
“Love us again,” says Donald Trump, offering a fair trade deal and promising tariff reduction for India.
The United States of America is also mentioned in relation to diplomatic developments"""

# ---- STEP 1: Merge subwords ----
ner_tokens = nlp(example)

merged = []
current_word = ""
current_label = None
current_scores = []

for tok in ner_tokens:
    word = tok["word"]
    label = tok["entity"]
    score = tok["score"]

    if word.startswith("##"):
        current_word += word[2:]
        current_scores.append(score)
    else:
        if current_word:
            merged.append({
                "word": current_word,
                "entity": current_label,
                "score": sum(current_scores) / len(current_scores)
            })
        current_word = word
        current_label = label
        current_scores = [score]

# final word
if current_word:
    merged.append({
        "word": current_word,
        "entity": current_label,
        "score": sum(current_scores) / len(current_scores)
    })

# ---- STEP 2: Group contiguous entities ----
grouped = []
buffer = {"entity": None, "words": []}

for ent in merged:
    tag = ent["entity"]

    # entity label is like B-PER, I-PER → extract type: PER
    ent_type = tag.split("-")[-1]

    if buffer["entity"] != ent_type:
        if buffer["words"]:
            grouped.append(buffer)
        buffer = {"entity": ent_type, "words": [ent["word"]]}
    else:
        buffer["words"].append(ent["word"])

if buffer["words"]:
    grouped.append(buffer)

# ---- STEP 3: Print final clean IOB ----
print(f"{'WORD':<15}TAG")
print("-" * 30)

for g in grouped:
    etype = g["entity"]
    words = g["words"]

    print(f"{words[0]:<15}B-{etype}")
    for w in words[1:]:
        print(f"{w:<15}I-{etype}")
