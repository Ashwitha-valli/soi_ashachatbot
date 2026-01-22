document.addEventListener('DOMContentLoaded', () => {
    loadLanguages();

    document.getElementById('userInput').addEventListener('keypress', function (e) {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });
});

async function loadLanguages() {
    try {
        const response = await fetch('/api/languages');
        const languages = await response.json();
        const selector = document.getElementById('languageSelect');
        languages.forEach(lang => {
            const option = document.createElement('option');
            option.value = lang.code;
            option.textContent = lang.name;
            selector.appendChild(option);
        });
    } catch (e) {
        console.error("Failed to load languages");
    }
}

async function sendMessage() {
    const inputField = document.getElementById('userInput');
    const text = inputField.value.trim();
    if (!text) return;

    const lang = document.getElementById('languageSelect').value;

    // Display user message
    addMessage(text, 'user-message');
    inputField.value = '';

    // Call API
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: text, language: lang })
        });
        const data = await response.json();
        addMessage(data.response, 'bot-message');
    } catch (e) {
        addMessage("Error connecting to server.", 'bot-message');
    }
}

function addMessage(text, className) {
    const chatContainer = document.getElementById('chatContainer');
    const div = document.createElement('div');
    div.classList.add('message', className);
    div.textContent = text;
    chatContainer.appendChild(div);
    chatContainer.scrollTop = chatContainer.scrollHeight;
}
