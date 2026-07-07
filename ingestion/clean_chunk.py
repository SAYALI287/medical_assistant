import json, os, re

FIELDS = {
    "indications_and_usage": "Uses",
    "dosage_and_administration": "Dosage",
    "warnings": "Warnings",
    "contraindications": "Who should avoid this",
    "adverse_reactions": "Side effects",
    "drug_interactions": "Drug interactions",
}

def clean_text(text):
    text = re.sub(r"\s+", " ", text).strip()
    return text

def chunk_drug_file(filepath):
    with open(filepath) as f:
        data = json.load(f)

    brand = data.get("openfda", {}).get("brand_name", ["Unknown"])[0]
    chunks = []

    for field, label in FIELDS.items():
        if field in data:
            content = clean_text(" ".join(data[field]))
            chunks.append({
                "text": f"{label} of {brand}: {content}",
                "metadata": {"drug": brand, "section": label, "source": "openFDA"}
            })
    return chunks

if __name__ == "__main__":
    all_chunks = []
    for fname in os.listdir("data/raw"):
        all_chunks.extend(chunk_drug_file(f"data/raw/{fname}"))

    os.makedirs("data/processed", exist_ok=True)
    with open("data/processed/chunks.json", "w") as f:
        json.dump(all_chunks, f, indent=2)
    print(f"Created {len(all_chunks)} chunks. Saved to data/processed/chunks.json")
