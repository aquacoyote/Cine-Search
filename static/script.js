/* --- 1. Global Loading Spinner Logic --- */
document.addEventListener("DOMContentLoaded", () => {
    // Inject the spinner HTML into the body automatically
    const loaderHTML = `
        <div class="loader-overlay" id="global-loader">
            <div class="spinner"></div>
            <p style="color:white; font-weight:500;">Loading...</p>
        </div>
    `;
    document.body.insertAdjacentHTML('beforeend', loaderHTML);

    const loader = document.getElementById("global-loader");

    // Show spinner when searching
    const forms = document.querySelectorAll("form");
    forms.forEach(form => {
        form.addEventListener("submit", () => loader.style.display = "flex");
    });

    // Show spinner when clicking movie links
    document.querySelectorAll("a.card, .tag, .btn-watchlist").forEach(link => {
        link.addEventListener("click", function(e) {
            // Only show if it's a real link navigation
            if (this.href && !this.href.includes('#') && !this.href.includes('javascript')) {
                loader.style.display = "flex";
            }
        });
    });
});

/* --- 2. Search Suggestions (Your Original Code Improved) --- */
const searchInput = document.getElementById("search");
const suggestionsBox = document.getElementById("suggestions");
const finalQuery = document.getElementById("finalQuery");

if (searchInput) {
    searchInput.addEventListener("input", async () => {
        const query = searchInput.value.trim();
        suggestionsBox.innerHTML = "";
        if (query.length < 2) return;

        try {
            const res = await fetch(`/suggest?q=${query}`);
            const data = await res.json();

            data.results.forEach(movie => {
                const div = document.createElement("div");
                div.textContent = movie.title;
                div.onclick = () => {
                    finalQuery.value = movie.title;
                    document.querySelector("form").submit();
                };
                suggestionsBox.appendChild(div);
            });
        } catch (err) {
            console.log("Autocomplete error:", err);
        }
    });
}

/* --- 3. Watchlist Logic (Add/Remove) --- */
function toggleWatchlist(id, title, year, poster) {
    let list = JSON.parse(localStorage.getItem('watchlist') || '[]');
    const exists = list.some(m => m.id === id);
    const btn = document.getElementById('watchlist-btn');

    if (exists) {
        // Remove
        list = list.filter(m => m.id !== id);
        btn.innerHTML = '<span>+</span> Add to Watchlist';
        btn.classList.remove('active');
    } else {
        // Add
        list.push({ id, title, year, poster });
        btn.innerHTML = '<span>✓</span> Added to Watchlist';
        btn.classList.add('active');
    }

    localStorage.setItem('watchlist', JSON.stringify(list));
}

// Check status on page load
function checkWatchlistStatus(id) {
    const list = JSON.parse(localStorage.getItem('watchlist') || '[]');
    const exists = list.some(m => m.id === id);
    const btn = document.getElementById('watchlist-btn');
    
    if (exists && btn) {
        btn.innerHTML = '<span>✓</span> Added to Watchlist';
        btn.classList.add('active');
    }
}