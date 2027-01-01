import os
import json
import re
from sentence_transformers import SentenceTransformer, util
from transformers import pipeline
import torch

# === Constants ===
DATA_DIR = "data"
SECTIONS_FILE = "legal_book_sections.json"
ACT_INFO_FILE = "act_info.json"
TOP_K = 1
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# === Load Models ===
print("🔄 Loading models...")
embedding_model = SentenceTransformer('all-MiniLM-L6-v2', device=DEVICE)
summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6", device=0 if DEVICE == "cuda" else -1)

# === Load Data ===
def load_json(path):
    if not os.path.exists(path):
        print(f"❌ File not found: {path}")
        return None
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

ACT_INFO = load_json(os.path.join(DATA_DIR, ACT_INFO_FILE)) or {}
SECTIONS = load_json(os.path.join(DATA_DIR, SECTIONS_FILE)) or []

# === Intent Detection ===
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

# === Detect Act from ACT_INFO ===
def detect_act(query):
    query_lower = query.lower()
    for act_key in ACT_INFO:
        if re.search(rf"\b{re.escape(act_key.lower())}\b", query_lower):
            return act_key
    return None

# === Detect Possible Act from Section Sources ===
def detect_relevant_act(query):
    query_lower = query.lower()
    for section in SECTIONS:
        if query_lower in section.get("content", "").lower():
            return section.get("source")
    return None

# === Semantic Search ===
def semantic_search(query, sections, top_k=TOP_K):
    query_embedding = embedding_model.encode(query, convert_to_tensor=True)
    doc_texts = [f"{sec['title']}. {sec['content']}" for sec in sections]
    doc_embeddings = embedding_model.encode(doc_texts, convert_to_tensor=True)
    cosine_scores = util.cos_sim(query_embedding, doc_embeddings)[0]
    top_results = cosine_scores.topk(k=top_k)

    results = []
    for score, idx in zip(top_results.values, top_results.indices):
        results.append((score.item(), sections[idx.item()]))
    return results

# === Summarize Section Text ===
def summarize_text(text):
    try:
        if len(text.split()) < 30:
            return text
        summary = summarizer(text[:1000], max_length=150, min_length=30, do_sample=False)
        return summary[0]['summary_text']
    except Exception as e:
        print(f"⚠️ Summarization error: {e}")
        return text

# === Simple Display ===
def display_result(result, i):
    score, section = result
    title = section.get("title", "No Title")
    section_no = section.get("section_number", "Unknown")
    content = section.get("content", "")
    source = section.get("source", "Unknown")

    print(f"\n📌 Result {i} (Score: {score:.3f})")
    print(f"📘 Section {section_no}: {title}")
    print(f"📁 Source: {source}\n")
    print("📖 📄 Answer (Simple & Clear):")
    print("-" * 60)
    print(f"{summarize_text(content)}")
    print("-" * 60)

# === Answer with Gemini/GPT (Dummy) ===
def generate_answer(query):
    return f"[Layman Explanation Placeholder] Based on your query: '{query}', the legal meaning or punishment would typically involve sections from IPC."

# === Main Assistant ===
def main():
    print("📚 Legal Assistant Ready! Type 'exit' to quit.\n")

    while True:
        query = input("🔎 Your query: ").strip()
        if query.lower() == 'exit':
            print("👋 Goodbye!")
            break

        act_key = detect_act(query)
        if act_key:
            act = ACT_INFO.get(act_key, {})
            print(f"\n📘 {act.get('full_name', act_key)}")
            print(f"📝 Definition: {act.get('definition', 'N/A')}\n")
            print(f"⚖️ Penalty: {act.get('penalty', 'N/A')}\n")
            continue

        act_guess = detect_relevant_act(query)
        if act_guess:
            filtered_sections = [sec for sec in SECTIONS if act_guess.lower() in sec.get('source', '').lower()]
            print(f"🔍 Scoped to act: {act_guess}")
        else:
            filtered_sections = SECTIONS

        results = semantic_search(query, filtered_sections)

        if not results:
            print("❌ Sorry, no relevant legal section found.")
            continue

        for i, result in enumerate(results, 1):
            display_result(result, i)

        print("\n🧠 Layman Explanation:\n")
        print(generate_answer(query))

if __name__ == "__main__":
    main()
