const button = document.getElementById("createRoomBtn");
const result = document.getElementById("result");

button.addEventListener("click", async () => {
    result.innerHTML = "Creating room...";

    const response = await fetch("http://127.0.0.1:8000/create-room",{
        method: "POST"
    });

    const data = await response.json();

    result.innerHTML = `
        <h2>Room Created</h2>
        <p><strong>Room ID:</strong> ${data.room_id}</p>
        <p><strong>Host Link:</strong> <a href="${data.host_link}" target="_blank">${data.host_link}</a></p>
        <p><strong>Guest Link:</strong> <a href="${data.guest_link}" target="_blank">${data.guest_link}</a></p>
        <p><strong>WebSocket:</strong> ${data.websocket}</p>
    `;
});