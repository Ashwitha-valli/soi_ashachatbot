from flask import Flask, request, jsonify, render_template
from nlp_engine import NLPEngine
import os

app = Flask(__name__)

# Initialize NLP Engine
# Ensure the path is correct relative to where app.py is run
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'health_data.csv')
nlp_engine = NLPEngine(DATA_PATH)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/languages', methods=['GET'])
def get_languages():
    languages = nlp_engine.get_supported_languages()
    # Map codes to names for UI
    lang_map = {'en': 'English', 'hi': 'Hindi', 'ta': 'Tamil'}
    data = [{'code': l, 'name': lang_map.get(l, l)} for l in languages]
    return jsonify(data)

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    user_query = data.get('message', '')
    language = data.get('language', 'en')
    
    if not user_query:
        return jsonify({'response': 'Please say something.'})
    
    response = nlp_engine.get_response(user_query, language)
    
    if response is None:
        # Fallback for low confidence
        fallback_msgs = {
            'en': "I am not sure about that. Please visit your nearest Primary Health Centre (PHC) for advice.",
            'hi': "Mujhe iske baare mein pakka pata nahi hai. Kripya salah ke liye nazdeeki PHC jayen.",
            'ta': "இதைப்பற்றி எனக்கு உறுதியாக தெரியவில்லை. ஆலோசனைக்கு அருகில் உள்ள PHC-க்கு செல்லவும்."
        }
        response = fallback_msgs.get(language, fallback_msgs['en'])
        
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
