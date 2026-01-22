# System Architecture: ASHA Health Chatbot

## 1. High-Level Overview
The system is a standard 3-Tier Web Application designed for simplicity, explainability, and safety.

`[Client (Browser/Mob)] <---> [Flask Web Server] <---> [NLP Engine] <---> [CSV Dataset]`

## 2. Components

### A. Frontend (Client Layer)
- **Tech**: HTML5, CSS3, JavaScript (Fetch API).
- **Role**:
    - Renders the Chat Interface.
    - Handles Language Selection.
    - Captures User Input.
    - Displays Safety Disclaimer.

### B. Backend (Application Layer)
- **Tech**: Python 3.x, Flask.
- **Role**:
    - Exposes REST API endpoints (`/api/chat`).
    - Routes requests to the NLP Engine.
    - Handles static file serving.
    - **Safety Layer**: In a production version, this layer would also filter PII (Personally Identifiable Information).

### C. NLP Engine (Logic Layer)
- **Tech**: scikit-learn (TfidfVectorizer, Cosine Similarity), pandas.
- **Algorithm**:
    1.  **Preprocessing**: Load CSV, filter by selected Language.
    2.  **Vectorization**: Convert User Query and Dataset Questions into TF-IDF vectors.
    3.  **Similarity**: Compute Cosine Similarity between User Query Vector and all Dataset Question Vectors.
    4.  **Matching**: Select the question with the highest similarity score.
    5.  **Thresholding**: If Score < 0.2, return Fallback Response ("I don't know").
- **Why TF-IDF?**:
    - **Explainable**: We can prove exactly *why* a match was made (keyword overlap).
    - **Lightweight**: No heavy GPU or RAM required. Runs on basic hardware.
    - **Predictable**: Unlike LLMs, it will NEVER hallucinate medical advice not present in the CSV.

### D. Data Layer
- **Storage**: `health_data.csv`.
- **Schema**: `disease`, `language`, `user_query`, `response`.
- **Maintenance**: Easy for non-technical domain experts to update Excel/CSV files.

## 3. Scalability
- The dataset is loaded into memory. For <10,000 rows, this is instant.
- For larger datasets (~1M rows), sticking to TF-IDF is possible but we might switch to FAISS for faster similarity search.
- The Flask app can be deployed on Gunicorn/Nginx for concurrent user handling.
