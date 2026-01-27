from nlp_engine import NLPEngine
import os

def test_bot():
    print("=== ASHA Chatbot Verification ===")
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(base_dir, "data", "health_data.csv")
    
    engine = NLPEngine(data_path)
    
    test_cases = [
        ("symptoms of anemia", "en", "fatigue"),
        ("anemia ke lakshan", "hi", "thakan"),
        ("sugar symptoms", "en", "urination"),
        ("pregnancy danger", "en", "headache"),
        ("tb kya hai", "hi", "sankramak")
    ]
    
    for query, lang, expected in test_cases:
        print(f"\nQuery: '{query}' ({lang})")
        response = engine.get_response(query, lang)
        if response and expected.lower() in response["response"].lower():
            print(f"✅ SUCCESS: {response['response'][:50]}...")
        else:
            print(f"❌ FAILURE: {response}")

    unknown = engine.get_response("xyz123 random text", "en")
    if unknown["source"] == "fallback":
        print("\n✅ Fallback works correctly")
    else:
        print("\n❌ Fallback failed")

if __name__ == "__main__":
    test_bot()
