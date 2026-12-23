
// ==============================
// EDUGROW - JAVASCRIPT
// ==============================


// 1. MOBILE NAVIGATION

const menuToggle = document.getElementById("menuToggle");
const navLinks = document.getElementById("navLinks");

menuToggle.addEventListener("click", function () {

    const isOpen = navLinks.classList.toggle("show");

    menuToggle.setAttribute("aria-expanded", isOpen);

    menuToggle.textContent = isOpen ? "✕" : "☰";

});


// Close menu after clicking a navigation link

document.querySelectorAll(".nav-links a").forEach(link => {

    link.addEventListener("click", function () {

        navLinks.classList.remove("show");

        menuToggle.setAttribute("aria-expanded", "false");

        menuToggle.textContent = "☰";

    });

});


// 2. COURSE FILTERING

const filterButtons = document.querySelectorAll(".filter-btn");
const courseCards = document.querySelectorAll(".course-card");

filterButtons.forEach(button => {

    button.addEventListener("click", function () {

        const category = this.dataset.filter;

        filterButtons.forEach(btn => {
            btn.classList.remove("active");
        });

        this.classList.add("active");

        courseCards.forEach(card => {

            const cardCategory = card.dataset.category;

            if (category === "all" || category === cardCategory) {

                card.classList.remove("hidden");

            } else {

                card.classList.add("hidden");

            }

        });

    });

});


// 3. COURSE SELECTION

const courseLinks = document.querySelectorAll(".course-link");
const courseSelect = document.getElementById("course");

courseLinks.forEach(link => {

    link.addEventListener("click", function () {

        const selectedCourse = this.dataset.course;

        courseSelect.value = selectedCourse;

    });

});



// 4. CONTACT FORM AND WHATSAPP

const contactForm = document.getElementById("contactForm");
const formStatus = document.getElementById("formStatus");

// Use the institute's WhatsApp number with country code.
// Example: 919876543210 (91 = India)
const WHATSAPP_NUMBER = "919451579125";

contactForm.addEventListener("submit", function (event) {

    event.preventDefault();

    formStatus.textContent = "";
    formStatus.className = "form-status";

    if (!contactForm.reportValidity()) {
        return;
    }

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const phone = document.getElementById("phone").value.trim();
    const course = courseSelect.value;
    const message = document.getElementById("message").value.trim();

    // Validate mobile number
    if (!/^[6-9]\d{9}$/.test(phone)) {
        formStatus.textContent =
            "Please enter a valid 10-digit mobile number.";
        formStatus.classList.add("error");
        return;
    }

    // Validate WhatsApp number configuration
    if (!/^\d{10,15}$/.test(WHATSAPP_NUMBER)) {
        formStatus.textContent =
            "WhatsApp number is not configured correctly.";
        formStatus.classList.add("error");
        return;
    }

    const whatsappMessage = 
`Hello EduGrow!

I want to enquire about admission.

Name: ${name}
Email: ${email}
Phone: ${phone}
Course: ${course}

Message: ${message}`;

    const whatsappURL =
        `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(whatsappMessage)}`;

    // Open WhatsApp
    const whatsappWindow = window.open(
        whatsappURL,
        "_blank"
    );

    if (whatsappWindow) {
        formStatus.textContent =
            "Your enquiry is ready! Please send the message in WhatsApp.";
        formStatus.classList.add("success");
    } else {
        formStatus.textContent =
            "WhatsApp could not open. Please allow pop-ups and try again.";
        formStatus.classList.add("error");
    }

});



// 6. AUTOMATIC FOOTER YEAR

document.getElementById("year").textContent =
    new Date().getFullYear();


// 7. CONSOLE MESSAGE

console.log("EduGrow website loaded successfully!");


// 8. SCROLL REVEAL ANIMATION

const revealElements = document.querySelectorAll(
    ".section-heading, .about-image, .about-content, " +
    ".course-card, .faculty-card, .testimonial-card, " +
    ".contact-info, .contact-form, .results-content"
);

revealElements.forEach(element => {
    element.classList.add("reveal");
});

if ("IntersectionObserver" in window) {

    const revealObserver = new IntersectionObserver(
        (entries, observer) => {

            entries.forEach(entry => {

                if (entry.isIntersecting) {

                    entry.target.classList.add("active");

                    observer.unobserve(entry.target);

                }

            });

        },
        {
            threshold: 0.12
        }
    );

    revealElements.forEach(element => {
        revealObserver.observe(element);
    });

} else {

    revealElements.forEach(element => {
        element.classList.add("active");
    });

}

console.log("EduGrow scroll animations initialized!");
