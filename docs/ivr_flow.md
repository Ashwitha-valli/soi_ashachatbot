# IVR Call Flow & Design (Design Only)

This system allows users with feature phones (non-smartphones) to access health information via voice call.

## Call Flow Logic

1.  **Incoming Call** -> Detect Caller ID (Optional).
2.  **Welcome Message**: "Namaste! Welcome to ASHA Health Line."
3.  **Language Menu**:
    *   "For English, Press 1"
    *   "Hindi ke liye, 2 dabayein"
    *   "Tamil kaga, 3 azhuthavum"
4.  **Main Menu (Hindi Example - Press 2)**:
    *   "Khoon ki kami (Anemia) ke liye, 1 dabayein."
    *   "Garbhavastha jaankari ke liye, 2 dabayein."
    *   "Tikakaran ke liye, 3 dabayein."
    *   "Sugar (Diabetes) ke liye, 4 dabayein."
    *   "TB ke liye, 5 dabayein."
    *   "Dobara sunne ke liye, 0 dabayein."
5.  **Information Block (User Pressed 3)**:
    *   Plays Pre-recorded Audio: "Bachcho ka tikakaran janm se shuru hota hai. BCG, Polio, aur Hepatitis ka tika turant lagwayein..."
    *   "Main menu ke liye 9 dabayein. Call samapt karne ke liye * dabayein."

## Audio Script Samples (For Voice Artist)

### Segment: Welcome_Hindi
*Text*: "Namaste. ASHA Health Line mein aapka swagat hai. Yeh sewah gramin swasthya jagrukta ke liye hai. Hum kisi bhi dawai ka sujhav nahi dete."
*(Tone: Warm, Clear, Slow paced)*

### Segment: Diabetes_Symptoms_Hindi
*Text*: "Sugar ki bimari ke lakshan hain: baar-baar peshab aana, bahut bhookh aur pyaas lagna, aur chot ka jaldi na bharna. Agar aisa ho, toh PHC jaker jaanch karwayein."
*(Tone: Informative, Serious but reassuring)*

### Segment: Emergency_Disclaimer
*Text*: "Dhyan dein. Agar sthiti gambhir hai, toh kripya turant 108 dial karein ya nazdeeki aspatal jayen."
*(Tone: Urgent, Alert)*
