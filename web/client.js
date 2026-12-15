const socket = new WebSocket("ws://localhost:8765");
let myId = null;
let currentPlayer = null;
const status = document.getElementById("status");
const color = document.getElementById("color");

socket.addEventListener("open", function () {
    console.log("Connecté au serveur");
});

socket.addEventListener("message", function (event) {
    const message = JSON.parse(event.data);
    console.log(message.type);
    switch (message.type) {
        case "waiting":
            status.textContent = "En attente d'un adversaire...";
            break;
        case "start":
            myId = message.player_id;
            if (myId === 0) {
                color.textContent = "Tu joues le serpent vert";
            }else {
                color.textContent = "Tu joues le serpent rouge";
            }
            break;
        case "state":
            currentPlayer = message.game.current_player;
            drawGame(message.game);
            if (myId === currentPlayer) {
                status.textContent = "À toi de jouer";
            } else {
                status.textContent = "Tour de l'adversaire";
            }
            break;
        case "refused":
            status.textContent = "Coup refusé, choisis une autre direction";
            break;
        case "game_over":
            currentPlayer = null;
            drawGame(message.game);
            if (message.winner_id === myId) {
                status.textContent = "Tu as gagné !";
            } else {
                status.textContent = "Tu as perdu !";
            }
            break;
        case "move":
            break;
        case "opponent_left":
            currentPlayer = null;
            status.textContent = "Ton adversaire s'est déconnecté. Tu as gagné !";
            break;
        default:
            console.warn("Message inconnu :", message);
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