var $ = function (s) { return document.querySelector(s); };
var $$ = function (s) { return document.querySelectorAll(s); };

// Navbar (rAF se, taake scroll par site na atke)
var links = $$("#menu a"), secs = $$("section, header"), tick = false;
function onScroll() {
  tick = false;
  $("#nav").classList.toggle("scrolled", scrollY > 40);
  var cur = "home";
  secs.forEach(function (s) { if (scrollY >= s.offsetTop - 120) cur = s.id; });
  links.forEach(function (a) { a.classList.toggle("active", a.getAttribute("href") === "#" + cur); });
}
window.addEventListener("scroll", function () {
  if (!tick) { tick = true; requestAnimationFrame(onScroll); }
}, { passive: true });
onScroll();
$("#menuBtn").onclick = function () { $("#menu").classList.toggle("open"); };
links.forEach(function (a) { a.onclick = function () { $("#menu").classList.remove("open"); }; });

// Theme controller moved to final handler

// Typing
var words = ["Developer", "Frontend Builder", "Problem Solver"], w = 0, c = 0, del = false;
(function type() {
  var t = words[w]; $("#typed").textContent = t.substring(0, c);
  if (!del && c < t.length) { c++; setTimeout(type, 110); }
  else if (!del) { del = true; setTimeout(type, 1300); }
  else if (c > 0) { c--; setTimeout(type, 60); }
  else { del = false; w = (w + 1) % words.length; setTimeout(type, 300); }
})();

// Reveal + skill bars
var io = new IntersectionObserver(function (es) {
  es.forEach(function (e) {
    if (!e.isIntersecting) return;
    e.target.classList.add("show");
    e.target.querySelectorAll("[data-w]").forEach(function (b) { b.style.width = b.dataset.w + "%"; });
    io.unobserve(e.target);
  });
}, { threshold: .12 });
$$(".reveal").forEach(function (r) { io.observe(r); });

// Project filter
$$(".filters button").forEach(function (b) {
  b.onclick = function () {
    $$(".filters button").forEach(function (x) { x.classList.remove("on"); });
    b.classList.add("on");
    $$(".project").forEach(function (p) {
      p.style.display = (b.dataset.f === "all" || p.dataset.cat === b.dataset.f) ? "" : "none";
    });
  };
});

// Contact form ka message 5 second baad khud ghayab
document.querySelectorAll(".flash").forEach(function (f) {
  setTimeout(function () { f.style.opacity = "0"; }, 5000);
});
$("#yr").textContent = new Date().getFullYear();


/* Original Day Night Toggle - functionality only */
(function () {
    const root = document.documentElement;
    const btn = document.getElementById("themeBtn");

    function changeTheme() {
        const current = root.getAttribute("data-theme") || "dark";
        const next = current === "dark" ? "light" : "dark";
        root.setAttribute("data-theme", next);
        try { localStorage.setItem("pt", next); } catch (e) {}
    }

    if (btn) {
        btn.onclick = changeTheme;
    }
})();


// FINAL DAY NIGHT CONTROLLER
(function () {
    const root = document.documentElement;
    const btn = document.getElementById("themeBtn");

    function applyTheme(mode) {
        root.setAttribute("data-theme", mode);
        try { localStorage.setItem("pt", mode); } catch(e) {}
    }

    let saved = "dark";
    try { saved = localStorage.getItem("pt") || "dark"; } catch(e) {}
    applyTheme(saved);

    if (btn) {
        btn.onclick = function () {
            const current = root.getAttribute("data-theme");
            applyTheme(current === "light" ? "dark" : "light");
        };
    }
})();

/* FIX: Portfolio Statistics Counters */
document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll(".counters [data-n]").forEach(function (counter) {
        var target = parseInt(counter.getAttribute("data-n"), 10) || 0;
        counter.textContent = target;
    });
});

