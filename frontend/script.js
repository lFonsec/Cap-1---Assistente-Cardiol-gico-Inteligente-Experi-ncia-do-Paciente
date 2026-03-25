async function sendMessage() {
    const input = document.getElementById("message");
    const message = input.value;

    if (!message) return;

    const chatBox = document.getElementById("chat-box");

    chatBox.innerHTML += `<p class="user"><b>Você:</b> ${message}</p>`;

    input.value = "";

    try {
        const response = await fetch("http://127.0.0.1:5000/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({message})
        });

        const data = await response.json();

        // Mostrar resposta do bot
        chatBox.innerHTML += `<p class="bot"><b>Bot:</b> ${data.response}</p>`;

        chatBox.scrollTop = chatBox.scrollHeight;

    } catch (error) {
        chatBox.innerHTML += `<p class="bot">Erro ao conectar com o servidor.</p>`;
    }
}