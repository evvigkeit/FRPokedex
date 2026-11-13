window.addEventListener("load", function() {
    const containerElement = document.getElementById('container');
    const success = containerElement.dataset.success;
    console.log(success);
    if (success != "true") {
            // Показываем уведомление
        const error_popup = document.getElementById('error_popup')
        error_popup.classList.add('show');
    }
});
setTimeout(() => error_popup.classList.remove('show'), 3000)