document.addEventListener('DOMContentLoaded', async () => {
    // Dynamically load chatbot.html content
    const response = await fetch('/static/chatbot/chatbot.html');
    const chatbotHtml = await response.text();
    document.body.insertAdjacentHTML('beforeend', chatbotHtml);

    const chatbotPanel = document.getElementById('chatbot-panel');
    const openChatButton = document.getElementById('open-chat-button');
    const closeChatButton = document.getElementById('close-chat');
    const chatInput = document.getElementById('chat-input');
    const chatSendButton = document.getElementById('chat-send');
    const chatDisplay = document.getElementById('chat-display');

    let chatHistory = []; // New: In-memory chat history

    // Function to render chat history
    const renderChatHistory = () => {
        chatDisplay.innerHTML = ''; // Clear current display
        chatHistory.forEach(message => {
            chatDisplay.innerHTML += `<div class="chat-message ${message.sender}-message"><p>${message.text}</p></div>`;
        });
        chatDisplay.scrollTop = chatDisplay.scrollHeight;
    };

    // New: Initial bot message to add to history
    chatHistory.push({ sender: 'bot', text: 'Hello! Ask me anything about the book.' });
    renderChatHistory();

    // Function to toggle chat panel visibility
    openChatButton.addEventListener('click', () => {
        chatbotPanel.style.display = 'flex';
        openChatButton.style.display = 'none';
        renderChatHistory(); // Render history when opening
    });

    closeChatButton.addEventListener('click', () => {
        chatbotPanel.style.display = 'none';
        openChatButton.style.display = 'block';
    });

    // Function to send message
    const sendMessage = () => {
        const userMessage = chatInput.value.trim();
        if (userMessage) {
            chatHistory.push({ sender: 'user', text: userMessage }); // Add to history
            renderChatHistory(); // Render updated history
            chatInput.value = ''; // Clear input

            // Show thinking message
            const thinkingMessageDiv = document.createElement('div');
            thinkingMessageDiv.classList.add('chat-message', 'bot-message', 'thinking-message');
            thinkingMessageDiv.innerHTML = `<p>Thinking...</p>`;
            chatDisplay.appendChild(thinkingMessageDiv);
            chatDisplay.scrollTop = chatDisplay.scrollHeight;

            // Send message to backend
            fetch('http://127.0.0.1:8001/chat', { // Backend URL
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ question: userMessage }),
            })
            .then(response => response.json())
            .then(data => {
                // Remove thinking message
                chatDisplay.removeChild(thinkingMessageDiv);
                // Display bot response
                const botMessage = data.answer;
                chatHistory.push({ sender: 'bot', text: botMessage }); // Add to history
                renderChatHistory(); // Render updated history
            })
            .catch(error => {
                console.error('Error:', error);
                chatDisplay.removeChild(thinkingMessageDiv);
                chatHistory.push({ sender: 'bot', text: 'Error: Could not connect to the chatbot.' }); // Add error to history
                renderChatHistory(); // Render updated history
            });
        }
    };

    // Send message on button click
    chatSendButton.addEventListener('click', sendMessage);

    // Send message on Enter key press
    chatInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });
});

