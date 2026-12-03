document.getElementById("submit-button").addEventListener("click", function(event) {

    event.preventDefault();

    let name = document.getElementById("name").value;

    document.getElementById("success-message").innerText =
        "Registration successful for " + name + "!";

});