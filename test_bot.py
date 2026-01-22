from nlp_engine import NLPEngine
import os

def test_bot():
    print("=== ASHA Chatbot Verification Script ===")
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(base_dir, "data", "health_data.csv")
    
    print(f"Loading data from: {data_path}")
    engine = NLPEngine(data_path)
    
    # Test Cases: (Query, Language, Expected Keyword in response)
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
        
        if response and expected.lower() in response.lower():
            print(f"✅ SUCCESS. Response: {response[:50]}...")
        else:
            print(f"❌ FAILURE. Response: {response}")

    print("\n=== Testing Fallback ===")
    unknown = engine.get_response("xyz123 random text", "en")
    if unknown is None:
         print("✅ Low confidence correctly returned None")
    else:
         print(f"❌ Should have returned None, got: {unknown}")

if __name__ == "__main__":
    test_bot()
