let conversationId = null;

const chatBox = document.getElementById("chat-box");
const messageInput =
    document.getElementById("message-input");

const sendButton =
    document.getElementById("send-button");


function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}


function formatMessage(message) {
    return escapeHtml(message)
        .replace(/\n/g, "<br>");
}


function scrollToBottom() {
    chatBox.scrollTop =
        chatBox.scrollHeight;
}


function addMessage(message, sender) {

    const messageDiv =
        document.createElement("div");

    messageDiv.classList.add("message");

    if (sender === "user") {

        messageDiv.classList.add("user-message");

        messageDiv.innerHTML = `
            <div class="message-content">
                ${escapeHtml(message)}
            </div>
        `;

    } else {

        messageDiv.classList.add("bot-message");

        messageDiv.innerHTML = `
            <div class="avatar">
                AI
            </div>

            <div class="message-content">
                ${formatMessage(message)}
            </div>
        `;
    }

    chatBox.appendChild(messageDiv);

    scrollToBottom();
}


function showTyping() {

    const typingDiv =
        document.createElement("div");

    typingDiv.id = "typing-indicator";

    typingDiv.className =
        "message bot-message";

    typingDiv.innerHTML = `
        <div class="avatar">
            AI
        </div>

        <div class="message-content typing">
            <span></span>
            <span></span>
            <span></span>
        </div>
    `;

    chatBox.appendChild(typingDiv);

    scrollToBottom();
}


function removeTyping() {

    const typing =
        document.getElementById(
            "typing-indicator"
        );

    if (typing) {
        typing.remove();
    }
}


async function sendMessage() {

    const message =
        messageInput.value.trim();

    if (!message) {
        return;
    }

    addMessage(message, "user");

    messageInput.value = "";

    sendButton.disabled = true;

    showTyping();

    try {

        const response =
            await fetch("/chat", {

                method: "POST",

                headers: {
                    "Content-Type":
                        "application/json"
                },

                body: JSON.stringify({

                    message: message,

                    conversation_id:
                        conversationId

                })

            });


        const data =
            await response.json();


        if (!response.ok) {

            throw new Error(
                data.detail ||
                "Something went wrong"
            );

        }


        conversationId =
            data.conversation_id;


        removeTyping();


        addMessage(
            data.response,
            "bot"
        );


    } catch (error) {

        removeTyping();

        addMessage(
            "Sorry, something went wrong. Please try again.",
            "bot"
        );

        console.error(error);

    } finally {

        sendButton.disabled = false;

        messageInput.focus();
    }
}


function sendQuickMessage(message) {

    messageInput.value = message;

    sendMessage();
}


function startNewChat() {

    conversationId = null;

    chatBox.innerHTML = `

        <div class="welcome">

            <div class="welcome-icon">
                ✦
            </div>

            <h2>Find your next home.</h2>

            <p>
                Start a new conversation with
                Northstar Homes AI.
            </p>

        </div>


        <div class="message bot-message">

            <div class="avatar">
                AI
            </div>

            <div class="message-content">

                Hi! 👋

                <br><br>

                I'm here to help you explore
                Northstar One.

                <br><br>

                Are you interested in a
                2 BHK or 3 BHK?

            </div>

        </div>

    `;

    messageInput.focus();
}


messageInput.addEventListener(
    "keydown",
    function (event) {

        if (
            event.key === "Enter" &&
            !event.shiftKey
        ) {

            event.preventDefault();

            sendMessage();

        }

    }
);