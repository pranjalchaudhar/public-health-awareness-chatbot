# kb.py
import sqlite3
import numpy as np
from sentence_transformers import SentenceTransformer

DB_PATH = "health_kb.db"

# Load multilingual Sentence Transformer model (works for Hindi, Marathi, Gujarati, Tamil, etc.)
model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')

def get_connection():
    return sqlite3.connect(DB_PATH)

def create_tables():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS knowledge (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT,
            answer TEXT,
            embedding BLOB
        );
    """)
    conn.commit()
    conn.close()

def store_entry(question, answer):
    """Store question-answer pair with embedding"""
    conn = get_connection()
    cur = conn.cursor()

    embedding = model.encode([question])[0]
    embedding_bytes = embedding.tobytes()

    cur.execute("INSERT INTO knowledge (question, answer, embedding) VALUES (?, ?, ?)",
                (question, answer, embedding_bytes))
    conn.commit()
    conn.close()

def search_answer(user_query, top_k=1):
    """Find best matching answer using cosine similarity"""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT question, answer, embedding FROM knowledge")
    rows = cur.fetchall()
    conn.close()

    if not rows:
        return "I don't have information on that yet."

    query_emb = model.encode([user_query])[0]

    best_answer = None
    best_score = -1

    for q, ans, emb_bytes in rows:
        emb = np.frombuffer(emb_bytes, dtype=np.float32)
        score = np.dot(query_emb, emb) / (np.linalg.norm(query_emb) * np.linalg.norm(emb))

        if score > best_score:
            best_score = score
            best_answer = ans

    return best_answer
