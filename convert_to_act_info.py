import json
import os
import re

DATA_DIR = "data"
INPUT_FILE = os.path.join(DATA_DIR, "legal_book_sections.json")
OUTPUT_FILE = os.path.join(DATA_DIR, "act_info.json")

def clean_text(text):
    """Clean and normalize text by stripping excessive spaces and newlines."""
    return re.sub(r"\s+", " ", text).strip()

def generate_act_key(act_name):
    """
    Generate a key from act name, like:
    "Protection of Children from Sexual Offences Act, 2012" -> "POCSO"
    """
    words = [w for w in act_name.split() if len(w) > 3 and w[0].isalpha()]
    return "".join(w[0].upper() for w in words) or act_name[:5].upper()

def convert_sections_to_act_info(sections):
    """
    Convert list of sections (from legal_book_sections.json)
    into a dict keyed by act abbreviations with full info.
    """
    act_dict = {}

    for section in sections:
        act_name = section.get("act_name", "").strip()
        title = section.get("title", "").strip()
        content = section.get("content", "").strip()

        if not act_name:
            continue  # Skip sections without act name

        key = generate_act_key(act_name)

        if key not in act_dict:
            act_dict[key] = {
                "full_name": act_name,
                "definition": "",
                "penalty": "",
                "relevant_sections": []
            }

        content_lower = content.lower()

        # Heuristically assign content to definition or penalty
        if any(kw in content_lower for kw in ["definition", "means", "shall mean"]):
            if len(content) > len(act_dict[key]["definition"]):
                act_dict[key]["definition"] = clean_text(content)
        elif any(kw in content_lower for kw in ["penalty", "punishment", "imprisonment", "fine", "liable to"]):
            if len(content) > len(act_dict[key]["penalty"]):
                act_dict[key]["penalty"] = clean_text(content)
        else:
            # Add to relevant sections list if title is non-empty
            if title:
                cleaned_title = re.sub(r"[^\w\s:-]", "", title).strip()
                if cleaned_title and cleaned_title not in act_dict[key]["relevant_sections"]:
                    act_dict[key]["relevant_sections"].append(cleaned_title)

    return act_dict

def main():
    if not os.path.exists(INPUT_FILE):
        print(f"❌ Input file not found: {INPUT_FILE}")
        return

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        try:
            sections = json.load(f)
        except json.JSONDecodeError as e:
            print(f"❌ Failed to parse JSON: {e}")
            return

    act_info = convert_sections_to_act_info(sections)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(act_info, f, indent=2, ensure_ascii=False)

    print(f"✅ Converted act info saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
