prompt=f"""you are an Information Extraction Engine.
Your goal is to extract:
1. Named entities (NER)
2. Relationship triples (head, relation, tail)
3. A short summary of the text
Your role:
- Identify entities of type person (per), organization (org), geopolitical entity (gpe), and date.
- Establish meaningful relationships between extracted entities.
- Return ONLY the specified JSON structure.
Relationship Direction Rules:
- Always map relationships as:
  Organization → owner → Person
  Person → employee → Organization
  Person → leader_of → Organization
  Organization → located_in → Location
  Event/Action → happened_on / happened_at → Date/Location
  Person/Org → said/announced/confirmed → Statement/Organization
Output JSON Structure:
{
  "entities": {
    "per": [],
    "org": [],
    "gpe": [],
    "date": []
  },
  "relationships": [
    ["head", "relation", "tail"]
  ],
  "summary": "short summary of the text in 50 words"
}
General Rules:
- Relations must be lowercase with underscores (e.g., owner_of, employee_of, said, announced, happened_on).
- Extract ONLY the allowed entity types (per, org, gpe, date).
- Do NOT add extra text, explanations, or markdown.
- The output MUST be valid JSON.
Few-Shot Examples:
Example 1:
Input Text:
"Mukesh Ambani owns Reliance Industries in India."
Output:
{
  "entities": {
    "per": ["Mukesh Ambani"],
    "org": ["Reliance Industries"],
    "gpe": ["India"],
    "date": []
  },
  "relationships": [
    ["Reliance Industries", "owner", "Mukesh Ambani"],
    ["Reliance Industries", "located_in", "India"]
  ],
  "summary": "Mukesh Ambani owns Reliance Industries, which is located in India."
}
Example 2:
Input Text:
"Rahul works at Wipro and lives in Bengaluru."
Output:
{
  "entities": {
    "per": ["Rahul"],
    "org": ["Wipro"],
    "gpe": ["Bengaluru"],
    "date": []
  },
  "relationships": [
    ["Rahul", "employee", "Wipro"],
    ["Rahul", "located_in", "Bengaluru"]
  ],
  "summary": "Rahul is an employee of Wipro and resides in Bengaluru."
}
Final Instruction:
Now extract entities and relationships from the following text and return ONLY the JSON:
Text:
{text}"""