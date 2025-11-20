import spacy

# Load RoBERTa Transformer NER model
print("Loading RoBERTa NER model...")
nlp = spacy.load("en_core_web_trf")


text = """ 4 nutritious sweetening choices for childrenYour Healing Abilities According To Your Birth DateHyundai i20 explodes in Delhi, Swift Dzire found with explosives in Faridabad: Are the two linked?Best foods to boost your child’s brain developmentWhy do some snakes have horns and how they use it7 unanswered questions after Red Fort blast: What really happened in that Hyundai i20 car?From reunion with Salman Khan on Bigg Boss 17 to Indian Idol: Dharmendra’s iconic TV appearancesThis common bedtime supplement might be good for sleep, but it can put our hearts at risk123 Photostories10 phrases that can magically motivate a childWhy more young Indians are showing high uric acid? How is it impacting heart, and 3 basic lifestyle changes to reduce it in one monthFrom honey to dates: 4 nutritious sweetening choices for childrenYour Healing Abilities According To Your Birth DateHyundai i20 explodes in Delhi, Swift Dzire found with explosives in Faridabad: Are the two linked?Best foods to boost your child’s brain developmentWhy do some snakes have horns and how they use it7 unanswered questions after Red Fort blast: What really happened in that Hyundai i20 car?From reunion with Salman Khan on Bigg Boss 17 to Indian Idol: Dharmendra’s iconic TV appearancesThis common bedtime supplement might be good for sleep, but it can put our hearts at risk123 10 phrases that can magically motivate a childWhy more young Indians are showing high uric acid? How is it impacting heart, and 3 basic lifestyle changes to reduce it in one monthFrom honey to dates: 4 nutritious sweetening choices for childrenYour Healing Abilities According To Your Birth DateHyundai i20 explodes in Delhi, Swift Dzire found with explosives in Faridabad: Are the two linked?Best foods to boost your child’s brain developmentWhy do some snakes have horns and how they use it7 unanswered questions after Red Fort blast: What really happened in that Hyundai i20 car?From reunion with Salman Khan on Bigg Boss 17 to Indian Idol: Dharmendra’s iconic TV appearancesThis common bedtime supplement might be good for sleep"""

doc = nlp(text)

print(f"{'TOKEN':<20}{'IOB':<10}{'ENTITY-TYPE'}")


for token in doc:
    # token.ent_iob_ = B, I, or O
    # token.ent_type_ = entity type (PERSON, GPE, ORG, etc.)
    print(f"{token.text:<20}{token.ent_iob_:<10}{token.ent_type_}")
