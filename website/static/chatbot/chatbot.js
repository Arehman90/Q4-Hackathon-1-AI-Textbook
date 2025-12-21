document.addEventListener('DOMContentLoaded', async () => {
    const response = await fetch('/chatbot.html');
    const chatbotHtml = await response.text();
    document.body.insertAdjacentHTML('beforeend', chatbotHtml);

    const chatbotPanel = document.getElementById('chatbot-panel');
    const openChatButton = document.getElementById('open-chat-button');
    const closeChatButton = document.getElementById('close-chat');
    const chatInput = document.getElementById('chat-input');
    const chatSendButton = document.getElementById('chat-send');
    const chatDisplay = document.getElementById('chat-display');

    let chatHistory = [{ sender: 'bot', text: 'Hello! Ask me anything about the book.' }];

    const renderChatHistory = () => {
        chatDisplay.innerHTML = '';
        chatHistory.forEach(message => {
            const messageEl = document.createElement('div');
            messageEl.classList.add('chat-message', `${message.sender}-message`);
            const p = document.createElement('p');
            p.textContent = message.text;
            messageEl.appendChild(p);
            chatDisplay.appendChild(messageEl);
        });
        chatDisplay.scrollTop = chatDisplay.scrollHeight;
    };
    
    renderChatHistory();

    openChatButton.addEventListener('click', () => {
        chatbotPanel.style.display = 'flex';
        openChatButton.style.display = 'none';
    });

    closeChatButton.addEventListener('click', () => {
        chatbotPanel.style.display = 'none';
        openChatButton.style.display = 'block';
    });

    const sendMessage = async () => {
        const userMessage = chatInput.value.trim();
        if (!userMessage) return;

        chatHistory.push({ sender: 'user', text: userMessage });
        renderChatHistory();
        chatInput.value = '';

        const thinkingEl = document.createElement('div');
        thinkingEl.classList.add('chat-message', 'bot-message', 'thinking-message');
        const p = document.createElement('p');
        p.textContent = 'Thinking...';
        thinkingEl.appendChild(p);
        chatDisplay.appendChild(thinkingEl);
        chatDisplay.scrollTop = chatDisplay.scrollHeight;

        try {
            const res = await fetch('http://127.0.0.1:8001/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ question: userMessage }),
            });
            const data = await res.json();
            chatHistory.push({ sender: 'bot', text: data.answer });
        } catch (error) {
            console.error('Error:', error);
            chatHistory.push({ sender: 'bot', text: 'Error: Could not connect to the chatbot.' });
        } finally {
            renderChatHistory();
        }
    };

    chatSendButton.addEventListener('click', sendMessage);
    chatInput.addEventListener('keypress', (e) => e.key === 'Enter' && sendMessage());
});
