let current = 0;
let slides = document.querySelectorAll(".slide");
let player = document.getElementById("player");
let interval;
let isPaused = false;

function startAlbum() {
    document.getElementById("startScreen").style.display = "none";
    document.getElementById("album").style.display = "block";

    let music = document.getElementById("musicSelect").value;
    player.src = music;
    player.play();

    interval = setInterval(nextSlide, 5000);
}

function nextSlide() {
    slides[current].classList.remove("active");

    current++;

    if (current >= slides.length) {
        showEnd();
        return;
    }

    slides[current].classList.add("active");
}

function prevSlide() {
    if (current === 0) return;

    slides[current].classList.remove("active");
    current--;
    slides[current].classList.add("active");
}

function pauseAlbum() {
    isPaused = !isPaused;

    if (isPaused) {
        clearInterval(interval);
        player.pause();
    } else {
        interval = setInterval(nextSlide, 5000);
        player.play();
    }
}

function showEnd() {
    document.body.innerHTML = `
        <h1 style="text-align:center;margin-top:40vh;font-size:50px;">
            💖 THE END 💖
        </h1>`;
}

/* 🎮 Controls */
document.addEventListener("keydown", function(e) {
    if (e.code === "Space") pauseAlbum();
    if (e.code === "ArrowRight") nextSlide();
    if (e.code === "ArrowLeft") prevSlide();
});

document.addEventListener("click", function(e) {
    if (e.button === 0) nextSlide();
});

document.addEventListener("contextmenu", function(e) {
    e.preventDefault();
    prevSlide();
});