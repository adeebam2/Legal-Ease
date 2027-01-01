import os
import pdfplumber
import re
import json

DATA_DIR = "data"
OUTPUT_JSON = os.path.join(DATA_DIR, "legal_book_sections.json")

# Map of filename to act name and category
ACT_INFO = {
    "IPC_186045.pdf": ("Indian Penal Code, 1860", "Criminal Law"),
}

def extract_sections_from_pdf(file_path):
    sections = []
    filename = os.path.basename(file_path)
    act_name, category = ACT_INFO.get(filename, ("Unknown Act", "General Law"))

    print(f"Extracting from {file_path} ...")
    with pdfplumber.open(file_path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text()
            if not text:
                continue

            matches = re.findall(r'(Section\s+(\d+)[\s\-–:]*([^\n]+)?)', text, flags=re.IGNORECASE)
            for full_title, number, name in matches:
                section_number = number.strip()
                title_text = name.strip() if name else ""
                title = f"Section {section_number} - {title_text}"
                
                content_match = re.search(re.escape(full_title) + r'(.*?)(?=\nSection\s+\d+|\Z)', text, re.DOTALL | re.IGNORECASE)
                content = content_match.group(1).strip() if content_match else ""

                section = {
                    "title": title,
                    "section_number": section_number,
                    "act_name": act_name,
                    "content": content,
                    "keywords": extract_keywords(content),
                    "category": category,
                    "source": filename,
                    "page_number": i + 1,
                    "references": extract_references(content)
                }
                sections.append(section)

    print(f"Extracted {len(sections)} sections from {filename}")
    return sections

def extract_keywords(content):
    # Naive keyword extraction: pick 5 most frequent long words
    words = re.findall(r'\b[a-zA-Z]{5,}\b', content.lower())
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    keywords = sorted(freq, key=freq.get, reverse=True)[:5]
    return keywords

def extract_references(text):
    return re.findall(r'Section\s+\d+', text)

def main():
    all_sections = []

    for filename in os.listdir(DATA_DIR):
        if filename.endswith(".pdf"):
            filepath = os.path.join(DATA_DIR, filename)
            sections = extract_sections_from_pdf(filepath)
            all_sections.extend(sections)

    with open(OUTPUT_JSON, 'w', encoding='utf-8') as f:
        json.dump(all_sections, f, indent=2, ensure_ascii=False)
    print(f"\nSaved combined sections from all PDFs to {OUTPUT_JSON}")
    print(f"Total sections extracted: {len(all_sections)}")

if __name__ == "__main__":
    main()
