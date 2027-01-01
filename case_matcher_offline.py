import os
import json
import re
from sentence_transformers import SentenceTransformer, util
from transformers import pipeline
import torch
from fpdf import FPDF

# === Constants ===
DATA_DIR = "data"
SECTIONS_FILE = "legal_book_sections.json"
ACT_INFO_FILE = "act_info.json"
TOP_K = 1
MIN_TOKENS_TO_SUMMARIZE = 30
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

print("🔄 Loading models...")
embedding_model = SentenceTransformer('all-MiniLM-L6-v2', device=DEVICE)
summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6", device=0 if DEVICE == "cuda" else -1)
CRIME_KEYWORDS = {
    "robbery": ["robbery", "rob", "392", "390", "394"],
    "theft": ["theft", "steal", "379", "378"],
    "murder": ["murder", "kill", "302", "homicide"],
    "rape": ["rape", "sexual", "376"],
    "cheating": ["cheating", "fraud", "420"],
    "kidnapping": ["kidnap", "abduct", "363", "364"],
}
def get_crime_context_keywords(query):
    for crime, keywords in CRIME_KEYWORDS.items():
        if any(word in query.lower() for word in keywords):
            return keywords
    return []

def get_crime_context_keywords(query):
    for crime, keywords in CRIME_KEYWORDS.items():
        if any(word in query.lower() for word in keywords):
            return keywords
    return []

# === Load Data ===
def load_json(path):
    if not os.path.exists(path):
        print(f"❌ File not found: {path}")
        return None
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

ACT_INFO = load_json(os.path.join(DATA_DIR, ACT_INFO_FILE)) or {}
SECTIONS = load_json(os.path.join(DATA_DIR, SECTIONS_FILE)) or []

# === Detect Act in Query ===
def is_act_query(query):
    query_lower = query.lower()
    for act_key in ACT_INFO:
        if re.search(rf"\b{re.escape(act_key.lower())}\b", query_lower):
            return act_key
    return None

# === Handle Act Query ===
def handle_act_query(act_key):
    act = ACT_INFO[act_key]
    print(f"\n📘 {act.get('full_name', act_key)}\n")
    print(f"📝 Definition:\n{act.get('definition', 'N/A')}\n")
    print(f"⚖️ Penalty:\n{act.get('penalty', 'N/A')}\n")
    print("📑 Relevant Sections:")
    for sec in act.get('relevant_sections', []):
        print(f"- {sec}")
    print("\n" + "-"*50 + "\n")

# === Detect Intent ===
def detect_intent(query):
    q = query.lower()
    if "define" in q or "what is" in q or "meaning" in q:
        return "definition"
    elif "punishment" in q or "penalty" in q or "imprisonment" in q:
        return "penalty"
    elif "case" in q or "judgement" in q or "precedent" in q:
        return "case"
    elif "section" in q or re.search(r"\b\d+\b", q):
        return "section"
    else:
        return "generic"

# === Semantic Search ===
def semantic_search(query, sections, top_k=TOP_K):
    keywords = get_crime_context_keywords(query)
    if keywords:
        # Keep only sections containing one of these keywords
        filtered_sections = []
        for sec in sections:
            content = sec.get("content", "").lower()
            title = sec.get("title", "").lower()
            if any(k in content or k in title for k in keywords):
                filtered_sections.append(sec)
        sections = filtered_sections

    if not sections:
        return []

    # Now perform embedding search
    query_embedding = embedding_model.encode(query, convert_to_tensor=True)
    doc_texts = [f"{sec['title']}. {sec['content']}" for sec in sections]
    doc_embeddings = embedding_model.encode(doc_texts, convert_to_tensor=True)
    cosine_scores = util.cos_sim(query_embedding, doc_embeddings)[0]
    top_results = cosine_scores.topk(k=top_k)

    results = []
    for score, idx in zip(top_results.values, top_results.indices):
        results.append((score.item(), sections[idx.item()]))
    return results


# === Summarize Text ===
def summarize_text(text, max_length=150):
    if len(text.split()) < MIN_TOKENS_TO_SUMMARIZE:
        return text
    try:
        summary = summarizer(text[:1000], max_length=max_length, min_length=30, do_sample=False)
        return summary[0]['summary_text']
    except Exception as e:
        print(f"⚠️ Summarization error: {e}")
        return text

# === Export to PDF ===
def export_to_pdf(results, filename="search_results.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 10, "📚 Legal Query Results", align='C')
    pdf.ln()

    for i, (score, section) in enumerate(results, 1):
        pdf.set_font("Arial", 'B', 12)
        pdf.multi_cell(0, 10, f"\nResult {i} (Score: {score:.3f}) - {section.get('title', 'No Title')}")
        pdf.set_font("Arial", '', 11)
        cleaned = re.sub(r"\*+", "", section.get("content", ""))
        content = summarize_text(cleaned)
        pdf.multi_cell(0, 10, f"Source: {section.get('source', 'Unknown')}")
        pdf.multi_cell(0, 10, content)
        pdf.ln()
    pdf.output(filename)
    print(f"\n📄 PDF exported: {filename}")

# === Main ===
def main():
    if not SECTIONS:
        print("❌ Section data missing. Please run scraper.py first.")
        return

    print("\n📚 Legal AI Assistant – type 'exit' to quit\n")

    while True:
        query = input("🔎 Your query: ").strip()
        if query.lower() == 'exit':
            print("👋 Goodbye!")
            break

        act_key = is_act_query(query)
        if act_key:
            handle_act_query(act_key)
            continue

        intent = detect_intent(query)
        print(f"🧠 Detected intent: {intent}")

        results = semantic_search(query, SECTIONS)
        if not results:
            print("❌ No relevant sections found.")
            continue

        for i, (score, section) in enumerate(results, 1):
            title = section.get("title", "No Title")
            content_raw = section.get("content", "").strip()
            content = re.sub(r"\*+", "", content_raw)
            source = section.get("source", "Unknown")

            print(f"\n📌 Result {i} (Score: {score:.3f})")
            print(f"📘 Section: {title}")
            print(f"📁 Source: {source}\n")

            summary = summarize_text(content)
            print(f"📖 Summary:\n{summary}")
            print("-" * 80)

        export_choice = input("\n📝 Export to PDF? (y/n): ").strip().lower()
        if export_choice == 'y':
            export_to_pdf(results)

if __name__ == "__main__":
    main()
