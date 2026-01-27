import os
import re
from typing import Dict, List, Optional, Tuple
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class NLPEngine:
    """
    TF-IDF retrieval engine + safe RAG-style fallback (from CSV only)
    """
    _SCRIPT_RANGES = {
        "hi": (0x0900, 0x097F),
        "ta": (0x0B80, 0x0BFF),
        "ml": (0x0D00, 0x0D7F),
        "kn": (0x0C80, 0x0CFF),
    }

    _FRENCH_ACCENTS = set("éèêëàâîïôöùûçœæ")
    _FRENCH_FUNCTION_WORDS = {"le","la","les","un","une","et","est","bonjour","merci","vous","monsieur","madame"}
    _ENGLISH_FUNCTION_WORDS = {"the","and","is","hello","please","i","you","my"}

    def __init__(self, csv_path: str, similarity_threshold: float = 0.50):
        self.csv_path = csv_path
        self.similarity_threshold = similarity_threshold
        self.languages_supported = ["en", "hi", "ta", "ml", "kn", "fr"]

        # Structures
        self._dfs: Dict[str, pd.DataFrame] = {}
        self._vectorizers: Dict[str, TfidfVectorizer] = {}
        self._matrices: Dict[str, np.ndarray] = {}
        self._queries: Dict[str, List[str]] = {}
        self._responses: Dict[str, List[str]] = {}

        self._load_and_index()

    def _load_and_index(self):
        if not os.path.exists(self.csv_path):
            raise FileNotFoundError(f"CSV dataset not found at: {self.csv_path}")

        df = pd.read_csv(self.csv_path, dtype=str).fillna("")
        df.columns = [c.strip().lower() for c in df.columns]

        required = {"disease","language","user_query","response"}
        if not required.issubset(set(df.columns)):
            raise ValueError(f"CSV must contain columns: {required}")

        df["language"] = df["language"].str.strip().str.lower()

        for lang in self.languages_supported:
            sub = df[df["language"] == lang].copy()
            if sub.empty: continue

            queries = sub["user_query"].tolist()
            responses = sub["response"].tolist()
            vectorizer = TfidfVectorizer(ngram_range=(1,2), lowercase=True)
            matrix = vectorizer.fit_transform(queries)

            self._dfs[lang] = sub.reset_index(drop=True)
            self._vectorizers[lang] = vectorizer
            self._matrices[lang] = matrix
            self._queries[lang] = queries
            self._responses[lang] = responses

    def detect_language(self, text: str) -> Tuple[str, float]:
        if not text.strip(): return "en", 0.0

        for lang, (start, end) in self._SCRIPT_RANGES.items():
            if any(start <= ord(c) <= end for c in text):
                return lang, 0.99

        lower = text.lower()
        words = set(re.findall(r"\b[\w']+\b", lower))

        if any(c in self._FRENCH_ACCENTS for c in text):
            return "fr", 0.90
        if len(words & self._FRENCH_FUNCTION_WORDS) > len(words & self._ENGLISH_FUNCTION_WORDS):
            return "fr", 0.85
        if len(words & self._ENGLISH_FUNCTION_WORDS) >= len(words & self._FRENCH_FUNCTION_WORDS):
            return "en", 0.80
        return "en", 0.50

    def _get_best_match_in_lang(self, lang: str, text: str) -> Tuple[Optional[str], float]:
        if lang not in self._vectorizers: return None, 0.0
        user_vec = self._vectorizers[lang].transform([text])
        sims = cosine_similarity(user_vec, self._matrices[lang]).flatten()
        if sims.size == 0: return None, 0.0
        best_idx = int(np.argmax(sims))
        best_score = float(sims[best_idx])
        if best_score >= self.similarity_threshold:
            return self._responses[lang][best_idx], best_score
        return None, best_score

    def get_response(self, text: str, language: Optional[str] = None) -> Dict[str, Optional[str]]:
        requested_lang = (language or "auto").lower()
        if requested_lang == "auto":
            detected_lang, conf = self.detect_language(text)
        else:
            detected_lang = requested_lang
            conf = 0.99 if detected_lang in self.languages_supported else 0.5

        # TF-IDF retrieval
        resp, score = self._get_best_match_in_lang(detected_lang, text)
        if resp:
            return {"response": resp, "language": detected_lang, "score": f"{score:.4f}", "source": "csv"}

        # Fallback to English if different
        if detected_lang != "en":
            resp_en, score_en = self._get_best_match_in_lang("en", text)
            if resp_en:
                return {"response": resp_en, "language": "en", "score": f"{score_en:.4f}", "source": "csv"}

        # Safe fallback
        safe_fallback = (
            "I could not find a verified answer. Please consult a healthcare professional."
        )
        return {"response": safe_fallback, "language": detected_lang, "score": f"{max(score,0.0):.4f}", "source": "fallback"}
