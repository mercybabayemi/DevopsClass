var socket = io();

function sendMessage() {
    let username = document.getElementById("username").value;
    let message = document.getElementById("message").value;
    socket.emit("send_message", {username, message});
}

socket.on("receive_message", function(data) {
    let li = document.createElement("li");
    li.innerText = data.username + ": " + data.message;
    document.getElementById("messages").appendChild(li);
});
