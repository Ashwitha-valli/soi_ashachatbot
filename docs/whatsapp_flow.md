# WhatsApp Chatbot Logic Flow (Design Only)

This document outlines the conversation flow for the proposed WhatsApp integration. This is designed for the Twilio API / WhatsApp Business API.

## 1. Onboarding / Start
**User**: Sends "Hi" / "Namaste" / "Vanakkam"
**Bot**:
"Welcome to ASHA Health Assistant! 🏥
Please select your language:
1️⃣ English
2️⃣ Hindi (हिंदी)
3️⃣ Tamil (தமிழ்)"

## 2. Language Selection
**User**: "2" (Hindi)
**Bot**:
"Namaste! 🙏
Main nimnlikhit vishayon par aapki madad kar sakta hoon. Kripya number chunein:
1️⃣ Anemia (Khoon ki kami)
2️⃣ Garbhavastha (Pregnancy)
3️⃣ Tikakaran (Vaccination)
4️⃣ Diabetes (Sugar)
5️⃣ TB (Tuberculosis)"

## 3. Disease Selection & Specific Queries (Menu Driven)
**User**: "3" (Vaccination)
**Bot**:
"**Tikakaran (Vaccination)** 💉
Aap kya janna chahte hain?
1. Tika kab lagwayein? (Schedule)
2. Bukhar ho toh kya karein? (Side Effects)
3. Main Menu mein wapas jayen"

## 4. Response & Continuation
**User**: "1"
**Bot**:
"Janm ke samay BCG, OPV, Hep-B lagwayein. Phir 6, 10, aur 14 hafte par agle tike lagwayein. Card check karein.
---
Aur kuch janna hai?
Type 'Menu' to go back."

## Fallback Mechanism
If the user types a free-text question like "Mera sar dard hai":
- The System sends this text to the Backend API.
- If NLP Match Confidence > Threshold: Returns the Answer.
- If Low Confidence: "Kripya apne sawal ke liye 1-5 number chunein ya PHC jayen."
