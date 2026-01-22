import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

class NLPEngine:
    def __init__(self, data_path):
        """
        Initialize the NLP Engine with dataset.
        """
        self.data_path = data_path
        self.df = self._load_data()
        self.vectorizers = {} # Cache vectorizers per language if needed, or fit on fly for simplicity in MVP
        
    def _load_data(self):
        try:
            df = pd.read_csv(self.data_path)
            # Basic cleaning: drop NaNs
            df = df.dropna(subset=['user_query', 'response', 'language'])
            return df
        except Exception as e:
            print(f"Error loading data: {e}")
            return pd.DataFrame()

    def get_response(self, user_query, language):
        """
        Find best matching response using TF-IDF and Cosine Similarity.
        """
        if self.df.empty:
            return "System Error: Knowledge base not loaded."

        # Filter database by language
        lang_df = self.df[self.df['language'] == language].copy()
        
        if lang_df.empty:
            return "Language not supported or no data available."

        # Prepare corpus: Existing queries + Current user query
        corpus = lang_df['user_query'].tolist()
        
        # Fit TF-IDF on this language corpus
        vectorizer = TfidfVectorizer().fit(corpus)
        
        # Transform corpus and user query
        corpus_vectors = vectorizer.transform(corpus)
        query_vector = vectorizer.transform([user_query])
        
        # Calculate Cosine Similarity
        similarity_scores = cosine_similarity(query_vector, corpus_vectors).flatten()
        
        # Find best match
        best_match_idx = np.argmax(similarity_scores)
        best_score = similarity_scores[best_match_idx]
        
        # Threshold for 'I don't know' (Safety Fallback)
        THRESHOLD = 0.2
        
        if best_score < THRESHOLD:
            return None # Trigger fallback in app
        
        # Return the response corresponding to the matched query
        return lang_df.iloc[best_match_idx]['response']

    def get_supported_languages(self):
        if self.df.empty:
            return []
        return list(self.df['language'].unique())
