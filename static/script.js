document.addEventListener('DOMContentLoaded', () => {
    const chatForm = document.getElementById('chat-form');
    const userInput = document.getElementById('user-input');
    const chatHistory = document.getElementById('chat-history');

    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const query = userInput.value.trim();
        if (!query) return;

        // Add user message
        addMessage(query, 'user');
        userInput.value = '';

        // Show typing indicator
        const typingId = showTypingIndicator();

        try {
            const response = await fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ query: query })
            });

            if (!response.ok) throw new Error('Network response was not ok');

            const data = await response.json();

            // Remove typing indicator
            removeTypingIndicator(typingId);

            // Add bot response
            addMessage(data.response, 'bot');

        } catch (error) {
            console.error('Error:', error);
            removeTypingIndicator(typingId);
            addMessage("Sorry, I'm having trouble connecting to the server. Please try again later.", 'bot');
        }
    });

    function addMessage(text, sender) {
        const msgDiv = document.createElement('div');
        msgDiv.classList.add('message', `${sender}-message`);

        const avatar = document.createElement('div');
        avatar.classList.add('avatar');
        avatar.textContent = sender === 'bot' ? 'AI' : 'You';

        const content = document.createElement('div');
        content.classList.add('content');

        // Simple markdown parsing for bold text if needed, or just plain text
        // For now, let's treat it as text but respect newlines
        content.innerHTML = text.replace(/\n/g, '<br>');

        if (sender === 'bot') {
            msgDiv.appendChild(avatar);
            msgDiv.appendChild(content);
        } else {
            msgDiv.appendChild(content);
            msgDiv.appendChild(avatar);
        }

        chatHistory.appendChild(msgDiv);
        scrollToBottom();
    }

    function showTypingIndicator() {
        const id = 'typing-' + Date.now();
        const typingDiv = document.createElement('div');
        typingDiv.id = id;
        typingDiv.classList.add('typing-indicator', 'message');

        typingDiv.innerHTML = `
            <div class="dot"></div>
            <div class="dot"></div>
            <div class="dot"></div>
        `;

        chatHistory.appendChild(typingDiv);
        scrollToBottom();
        return id;
    }

    function removeTypingIndicator(id) {
        const el = document.getElementById(id);
        if (el) el.remove();
    }

    function scrollToBottom() {
        chatHistory.scrollTop = chatHistory.scrollHeight;
    }
});
