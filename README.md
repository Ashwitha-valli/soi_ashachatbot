# AI-Assisted Multilingual Public Health Awareness Chatbot

An MVP chatbot designed to assist ASHA workers and community volunteers in disseminating public health information accurately and safely.

## 📌 Project Objective
To provide instant, dataset-driven information on **Anemia, Maternal Health, Child Vaccination, Diabetes, and TB** in **English, Hindi, and Tamil**, strictly adhering to awareness/prevention guidelines without performing diagnosis.

## ⚠️ Medical Safety Disclaimer
> **This system is for EDUCATIONAL and AWARENESS purposes only.**
> - It does **NOT** replace a doctor or medical professional.
> - It does **NOT** prescribe medicines.
> - In case of emergency, **VISIT A HOSPITAL IMMEDIATELY**.

## 📂 Project Structure
```
asha_chatbot/
├── app.py                # Main Flask Application
├── nlp_engine.py         # TF-IDF & Cosine Similarity Logic
├── test_bot.py           # Verification Script
├── data/
│   └── health_data.csv   # Multilingual Knowledge Base
├── docs/                 # Design Artifacts
│   ├── whatsapp_flow.md  # WhatsApp Logic
│   ├── ivr_flow.md       # IVR Call Logic
│   └── architecture.md   # System Architecture
├── static/
│   ├── style.css         # Styling
│   └── script.js         # Frontend Logic
└── templates/
    └── index.html        # Chat Interface
```

## 🛠️ Tech Stack
- **Language**: Python 3.8+
- **Backend**: Flask
- **NLP**: scikit-learn (TF-IDF Vectorization), pandas
- **Frontend**: HTML5, CSS3, JavaScript

## 🚀 Setup & Run Instructions

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Verification Script** (Optional):
    ```bash
    python test_bot.py
    ```
    *This tests the NLP engine matches queries correctly without starting the server.*

3.  **Start the Server**:
    ```bash
    python app.py
    ```

4.  **Access the App**:
    Open your browser and navigate to: `http://localhost:5000`

## 🧪 Usage Guide
1.  **Select Language**: Choose English, Hindi, or Tamil from the dropdown.
2.  **Ask a Question**:
    - *English*: "Symptoms of TB?"
    - *Hindi*: "Anemia kya hai?"
    - *Tamil*: "நீரிழிவு நோயின் அறிகுறிகள் என்ன?"
3.  **View Response**: The bot provides awareness info and advises visiting a PHC.

## 🔮 Future Enhancements
- **Voice Support**: Integrate Web Speech API for inputs.
- **WhatsApp Integration**: Connect logic to Twilio API using the flow in `docs/whatsapp_flow.md`.
- **Admin Dashboard**: For doctors/admins to update `health_data.csv` easily.
