const socket = new WebSocket("ws://localhost:8765");
let myId = null;
let currentPlayer = null;

socket.addEventListener("open", function () {
    console.log("Connecté au serveur");
});

socket.addEventListener("message", function (event) {
    const message = JSON.parse(event.data);
    console.log(message.type);
    if (message.type === "state") {
        currentPlayer = message.game.current_player;
        drawGame(message.game);
    }

    if (message.type === "start") {
        myId = message.player_id;
    }
});

const CELL = 40;

function drawGame(game) {
    const canvas = document.getElementById("board");
    const ctx = canvas.getContext("2d");
    canvas.width = game.width * CELL;
    canvas.height = game.height * CELL;
    ctx.fillStyle = "grey";
    ctx.fillRect(0, 0, canvas.width, canvas.height)
    for (const cell of game.walls) {
        const [x, y] = cell;
        ctx.fillStyle = "black";
        ctx.fillRect(x * CELL, y * CELL, CELL-1, CELL-1);
    }

    const colors = ["green", "red"];
    for (let i = 0; i < game.snakes.length; i++) {
        ctx.fillStyle = colors[i];
        for (const cell of game.snakes[i]) {
            const [x, y] = cell;
            ctx.fillRect(x * CELL, y * CELL, CELL-1, CELL-1);
        }
    }
}


document.addEventListener("keydown", function (event) {
    // event.key vaut "ArrowUp", "ArrowDown", "ArrowLeft" ou "ArrowRight" pour les flèches
    const directions = {
        ArrowUp: "UP",
        ArrowDown: "DOWN",
        ArrowLeft: "LEFT",
        ArrowRight: "RIGHT"
    };

    const direction = directions[event.key];
    if (direction !== undefined) {
        event.preventDefault();
        if (myId !== null && myId === currentPlayer) {
            socket.send(direction);
        }
    }
});