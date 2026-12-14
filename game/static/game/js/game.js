const cards = document.querySelectorAll(".domino-card");
const sideButtons = document.querySelectorAll(".side-btn");

const playBtn = document.getElementById("playBtn");
const passBtn = document.getElementById("passBtn");
const restartBtn = document.getElementById("restartBtn");

const board = document.getElementById("gameBoard");
const message = document.getElementById("selectionMessage");

let selectedCard = null;
let selectedSide = "left";

function updateMessage(text) {
    message.textContent = text;
}

// Memilih kartu
cards.forEach(card => {
    card.addEventListener("click", () => {
        cards.forEach(item => item.classList.remove("selected"));

        card.classList.add("selected");
        selectedCard = card;

        const left = card.dataset.left;
        const right = card.dataset.right;

        updateMessage(`Selected tile: ${left} | ${right}`);
    });
});

// Memilih ujung meja
sideButtons.forEach(button => {
    button.addEventListener("click", () => {
        sideButtons.forEach(item => item.classList.remove("active"));

        button.classList.add("active");
        selectedSide = button.dataset.side;

        updateMessage(`Selected board side: ${selectedSide}`);
    });
});

// Preview interaksi lokal (belum mengubah game engine)
playBtn.addEventListener("click", () => {
    if (!selectedCard) {
        updateMessage("Please select a domino tile first.");
        return;
    }

    updateMessage(
        "Preview mode: tile selected for " + selectedSide +
        ". Backend integration is not connected yet."
    );
});

// Preview tombol pass
passBtn.addEventListener("click", () => {
    updateMessage(
        "Preview mode: pass action is waiting for backend integration."
    );
});

// Reset pilihan UI
restartBtn.addEventListener("click", () => {
    cards.forEach(card => card.classList.remove("selected"));
    sideButtons.forEach(button => button.classList.remove("active"));

    sideButtons[0].classList.add("active");

    selectedCard = null;
    selectedSide = "left";

    updateMessage("Interface selection has been reset.");
});
