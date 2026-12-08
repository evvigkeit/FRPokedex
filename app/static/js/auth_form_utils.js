document.querySelector("form").addEventListener("submit", submitForm); // call the function using the first css-selector "form" found as an argument


async function submitForm(event) {

    event.preventDefault(); // Decline the browser's default form submission behavior

    let formData = new FormData(event.target); // event.target — HTML element <form>

     // Gathering form data into an object
    let obj = {};
    formData.forEach((value, key) => {
        if (key == "username") {value = value.toLowerCase()}
        obj[key] = value;
    });

    let request;

    if (event.target.id == "auth_form") {
        request = new Request(event.target.action, {
            method: "POST",
            body: formData,
            credentials: 'include'
        })  
    }
    else {
    // Constructing the server request
    request = new Request(event.target.action, {
        method: "POST",
        body: JSON.stringify(obj),
        headers: {
            "Content-Type": "application/json"
        }
    });
};
    console.log(request)
    let response = await fetch(request);

    let data = await response.json();

    console.log(data)

    if (response.ok) {
        console.log(obj)
        window.location.href = `/profile/${obj.username}`;
    } 
    else if (response.status === 500) {  // compares without status check
        const error_popup = document.getElementById('error_popup')
        requestAnimationFrame(() => {   // a browser API that schedules a callback function to run right before the next screen repaint. It synchronizes visual updates with the display's refresh rate (such as 60Hz, 120Hz, or 144Hz) for smoother animations and better battery efficiency
            error_popup.classList.add('show');
        });
        setTimeout(() => error_popup.classList.remove('show'), 3000)
    }
    else {
        // change a content of the element with id = error_message
        let errorElement = document.getElementById("error_message");
        errorElement.textContent = data.error; 
    }
}