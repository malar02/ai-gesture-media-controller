const video = document.getElementById("player");

let previousGesture = "";
let previousAction = "";

function showToast(message) {

    const toast = document.getElementById("toast");

    toast.innerHTML = message;

    toast.classList.add("show");

    setTimeout(() => {
        toast.classList.remove("show");
    }, 2000);
}

function flashScreen() {

    const flash = document.getElementById("flash");

    flash.classList.add("active");

    setTimeout(() => {
        flash.classList.remove("active");
    }, 180);
}

async function checkGesture() {

    try {

        const response = await fetch("/gesture");

        const data = await response.json();

        const gesture = data.gesture;
        const action = data.action;

        // Screenshot animation
        if (action === "Screenshot" && previousAction !== "Screenshot") {

            flashScreen();
            showToast("📸 Screenshot Saved!");

        }

        previousAction = action;

        if (gesture === previousGesture)
            return;

        previousGesture = gesture;

        console.log("Gesture:", gesture);

        switch (gesture) {

            case "Open Palm":

                video.pause();

                showToast("⏸ Video Paused");

                break;

            case "Fist":

                video.play();

                showToast("▶ Video Playing");

                break;

            case "Thumbs Up":

                showToast("❤️ Video Liked");

                break;

        }

    }

    catch (err) {

        console.log(err);

    }

}

setInterval(checkGesture, 300);