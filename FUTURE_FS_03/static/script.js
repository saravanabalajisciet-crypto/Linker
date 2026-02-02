async function applyAITheme() {
    try {
        const response = await fetch("/api/nike");
        const data = await response.json();

        // Apply AI theme
        document.querySelector(".hero").style.background = data.bg;
        document.body.style.color = data.text;

        document.getElementById("theme-name").innerText =
            "Current Theme: " + data.theme;

        // AI-driven product highlight
        const cards = document.querySelectorAll(".product-card");

        cards.forEach(card => {
            card.classList.remove("highlight");
            card.style.opacity = "0.4";

            if (card.innerText === data.featured) {
                card.classList.add("highlight");
                card.style.opacity = "1";
            }
        });

    } catch (error) {
        console.error(error);
        alert("Error applying AI theme");
    }
}
