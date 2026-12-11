// Function to show or hide additional information
function toggleDetails() {

    // Select the additional information paragraph
    let details = document.getElementById("moreInfo");

    // Select the button
    let button = document.getElementById("toggleButton");

    // Toggle the hidden class
    details.classList.toggle("hidden");

    // Change button text based on visibility
    if (details.classList.contains("hidden")) {
        button.innerText = "Read More";
    }
    else {
        button.innerText = "Read Less";
    }
}