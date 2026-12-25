(function () {
    const root = document.documentElement;
    const btn = document.getElementById("themeBtn");

    function applyTheme(theme) {
        root.setAttribute("data-theme", theme);
        try { localStorage.setItem("pt", theme); } catch (e) {}
        if (btn) {
            btn.textContent = theme === "dark" ? "☀️" : "🌙";
            btn.title = theme === "dark" ? "Switch to Day Mode" : "Switch to Night Mode";
            btn.setAttribute("aria-label", btn.title);
        }
    }

    let saved = "dark";
    try { saved = localStorage.getItem("pt") || "dark"; } catch (e) {}
    applyTheme(saved);

    if (btn) {
        btn.onclick = function () {
            applyTheme(root.getAttribute("data-theme") === "light" ? "dark" : "light");
        };
    }
})();
