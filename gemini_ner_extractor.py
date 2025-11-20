import json
import time
import google.generativeai as genai


genai.configure(api_key="AIzaSyBHpU6sYfC4dtPlOpo5m7QhR0RsNFKEX_M")
model = genai.GenerativeModel("gemini-2.5-flash")
RETRIES = 3

PROMPT_TEMPLATE =PROMPT_TEMPLATE = """
You are an advanced Information Extraction Engine.

Your job is to extract:
1. A complete set of Named Entities  
2. ONLY long-term factual relationships  
3. A neutral 50-word summary  

The text may contain crime reports, scams, FIRs, police investigations, or other temporary incidents.  
These are NOT long-term relations. DO NOT convert them into relationships.

Your priority:
1 Extract *ALL possible entities* accurately.  
2 Extract *ONLY stable long-term relationships*.  
3 If no stable relationships exist → return an empty list.

=================================================================
### 1. ENTITY TYPES (extract as many as possible)
=================================================================
Extract **every entity** that clearly fits these categories:

- per (person names, full names, individuals)  
- org (companies, police departments, agencies, banks, media houses, govt bodies)  
- gpe (cities, states, countries, regions)  
- date (any date format: “2024”, “Aug 2023”, “Tuesday”, “Nov 11, 2025”)  
- Product (devices, apps, software, vehicles, branded items)  
- Money (all amounts: Rs 5 lakh, $20 million, 1.5 crore)

✔ Keep entity SPELLINGS **exactly as written**.  
✔ Do NOT split or merge names.  
✔ Do NOT generalize or normalize values.

=================================================================
### 2. ALLOWED LONG-TERM RELATIONSHIPS ONLY
=================================================================
PERSON → ROLE / IDENTITY  
- works_as  
- profession  
- holds_position  
- CEO_of  
- chairman_of  
- president_of  
- leader_of  

PERSON → EMPLOYMENT / OWNERSHIP  
- employed_at  
- works_for  
- founder_of  
- cofounder_of  
- owner_of  

PERSON → FAMILY  
- spouse_of  
- parent_of  
- child_of  
- sibling_of  

ORG → ORG  
- subsidiary_of  
- parent_company_of  
- operated_by  

ORG → LOCATION  
- headquartered_in  
- located_in  

AWARDS  
- award_received  
- awarded_by  

LEGAL / CRIMINAL (ONLY long-term stable relations)
- filed_FIR_against  
- arrested_by 
- booked_for  
- defrauded  
- duped  
- scammed
- blackmailed  
- honey_trapped  
- threatened  
- impersonated  
- demanded_money  
- trapped  
- met  
- contacted  
- transferred_money  
- cheated  
- investigated_by  
- seized_by  
- fraud_by
- accused_of
- victim_of
- charged_for  



=================================================================
### 3. OUTPUT JSON FORMAT (MANDATORY)
=================================================================
{
  "entities": {
    "per": [],
    "org": [],
    "gpe": [],
    "date": [],
    "Product": [],
    "Money": []
  },
  "relationships": [
    ["entity1", "relation", "entity2_or_value"]
  ],
  "summary": "50-word summary of the entire article"
}

=================================================================
### 4. RULES
=================================================================
- Extract entities from **title + content**.  
- Be exhaustive: capture ALL persons, orgs, cities, dates, and money amounts.  
- NEVER hallucinate facts or relations.  
- If unsure about a relationship → leave it out.  
- Summary must be EXACTLY ~50 words, neutral and factual.  
- Output ONLY JSON with no additional text.

=================================================================
Now extract JSON from this text:

{{text}}
"""


def gemini_extract(text):
    prompt = PROMPT_TEMPLATE.replace("{{text}}", text)

    for _ in range(RETRIES):
        try:
            resp = model.generate_content(prompt)
            raw = resp.text.strip().replace("```json", "").replace("```", "")

            start = raw.find("{")
            end = raw.rfind("}") + 1
            if start == -1 or end <= start:
                raise ValueError("No JSON found")

            parsed = json.loads(raw[start:end])

            ents = parsed.get("entities", {})
            for k in ["per", "org", "gpe", "date", "Product", "Money"]:
                ents.setdefault(k, [])

            rels = parsed.get("relationships", [])
            if not isinstance(rels, list):
                rels = []

            summary = parsed.get("summary", "")

            return {
                "entities": ents,
                "relationships": rels,
                "summary": summary
            }

        except Exception:
            time.sleep(1)

    return {
        "entities": {"per": [], "org": [], "gpe": [], "date": [], "Product": [], "Money": []},
        "relationships": [],
        "summary": ""
    }

def process_file(input_path, output_path):
    with open(input_path, "r", encoding="utf-8") as f:
        items = json.load(f)

    out = []
    for item in items:
        text = (
            item.get("title", "") + "\n\n" +
            item.get("content", "")
        )
        extracted = gemini_extract(text)

        out.append({
            "url": item.get("url", ""),
            "summary": extracted["summary"],
            "entities": extracted["entities"],
            "relationships": extracted["relationships"]
        })

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    start_time = time.time()
    process_file("economic_times.json", "gemini_output_1.json")
    end_time = time.time()
    print(f"Processing time: {end_time - start_time:.2f} seconds")
    print("Done")
