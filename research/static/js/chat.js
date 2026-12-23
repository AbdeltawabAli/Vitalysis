function sendMessage() {
    var userInput = document.getElementById("user-input").value;
    if (userInput.trim() === "") return;

    appendMessage(userInput, "user");
    document.getElementById("user-input").value = "";

    fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: userInput })
    })
    .then(response => response.json())
    .then(data => {
        var botResponse = data.response;
        appendMessage(botResponse, "bot");
    })
    .catch(error => console.error("Error:", error));
}

function appendMessage(message, sender) {
    var chatBox = document.getElementById("chat-box");
    var messageDiv = document.createElement("div");
    messageDiv.classList.add(sender);
    messageDiv.innerText = message;
    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.then(response => response.json())
    .then(data => {
        if (data && data.response) {
            var botResponse = data.response;
            appendMessage(botResponse, "bot");
        } else {
            console.error("Invalid response format", data);
        }
    })
    var chatBox = document.getElementById("chat-box");
if (!chatBox) {
    console.error("Chat box element not found!");
    return;
}}
