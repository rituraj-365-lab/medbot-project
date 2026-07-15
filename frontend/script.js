const BASE_URL = "http://127.0.0.1:5000";

// Start Watson Chat
document.getElementById("chatBtn").addEventListener("click", function () {

    const watsonButton = document.querySelector("[data-testid='launcher']");

    if (watsonButton) {

        watsonButton.click();

    } else {

        console.log("Watson Assistant is loading...");

    }

});

// Backend Health Check
async function checkBackend() {

    try {

        const response = await fetch(BASE_URL + "/health");

        const data = await response.json();

        console.log("Backend:", data);

    }

    catch (error) {

        console.error(error);

    }

}

checkBackend();