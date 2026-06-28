const sendBtn = document.getElementById("send-btn");
const questionInput = document.getElementById("question");
const chatBox = document.getElementById("chat-box");

// Focus on input
questionInput.focus();

// Button click
sendBtn.addEventListener("click", sendMessage);

// Enter key
questionInput.addEventListener("keypress", function (event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});

async function sendMessage() {

    console.log("sendMessage() called");

    const question = questionInput.value.trim();

    console.log("Question:", question);

    if (!question) {
        return;
    }

    // User message
    const userMessage = document.createElement("div");
    userMessage.className = "user-message";
    userMessage.innerText = question;
    chatBox.appendChild(userMessage);

    questionInput.value = "";

    // Bot placeholder
    const botMessage = document.createElement("div");
    botMessage.className = "bot-message";
    botMessage.innerText = "Thinking...";
    chatBox.appendChild(botMessage);

    chatBox.scrollTop = chatBox.scrollHeight;

    try {

        console.log("Sending request...");

        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        console.log("Response received");

        const data = await response.json();

        console.log(data);

        if (data.error) {
            botMessage.innerText = "❌ " + data.error;
            return;
        }

        let answer = data.answer;

        if (data.sources && data.sources.length > 0) {

            answer += "\n\n📚 Sources:\n";

            data.sources.forEach(page => {
                answer += `• Page ${page}\n`;
            });

        }

        botMessage.innerText = answer;

    }
    catch (error) {

        console.error(error);

        botMessage.innerText = "⚠️ Server Error";

    }

    chatBox.scrollTop = chatBox.scrollHeight;
}