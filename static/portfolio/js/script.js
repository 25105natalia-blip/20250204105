
document.addEventListener("DOMContentLoaded", function () {

    // Fecha navbar bainhira hili menu iha telefone
    const navLinks = document.querySelectorAll(".nav-link");
    const navbarMenu = document.querySelector(".navbar-collapse");

    navLinks.forEach(function (link) {
        link.addEventListener("click", function () {
            if (navbarMenu.classList.contains("show")) {
                const toggle = document.querySelector(".navbar-toggler");
                toggle.click();
            }
        });
    });

    // Animasaun ba skill progress bar
    const progressBars = document.querySelectorAll(".progress-bar");

    progressBars.forEach(function (bar) {
    const width = bar.getAttribute("aria-valuenow") + "%";
    bar.style.width = "0%";
    setTimeout(function () {
        bar.style.transition = "width 1.5s ease";
        bar.style.width = width;
    }, 300);
});
    });

});
