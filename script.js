var $ = function (s) { return document.querySelector(s); };
var $$ = function (s) { return document.querySelectorAll(s); };

// Navbar
var links = $$("#menu a"), secs = $$("section, header");
window.addEventListener("scroll", function () {
  $("#nav").classList.toggle("scrolled", scrollY > 40);
  var cur = "home";
  secs.forEach(function (s) { if (scrollY >= s.offsetTop - 120) cur = s.id; });
  links.forEach(function (a) { a.classList.toggle("active", a.getAttribute("href") === "#" + cur); });
});
$("#menuBtn").onclick = function () { $("#menu").classList.toggle("open"); };
links.forEach(function (a) { a.onclick = function () { $("#menu").classList.remove("open"); }; });

// Theme
$("#themeBtn").onclick = function () {
  var r = document.documentElement, n = r.getAttribute("data-theme") === "light" ? "dark" : "light";
  r.setAttribute("data-theme", n);
  try { localStorage.setItem("pt", n); } catch (e) {}
};

// Typing
var words = ["Developer", "Frontend Builder", "Problem Solver"], w = 0, c = 0, del = false;
(function type() {
  var t = words[w]; $("#typed").textContent = t.substring(0, c);
  if (!del && c < t.length) { c++; setTimeout(type, 110); }
  else if (!del) { del = true; setTimeout(type, 1300); }
  else if (c > 0) { c--; setTimeout(type, 60); }
  else { del = false; w = (w + 1) % words.length; setTimeout(type, 300); }
})();

// Marquee: list do baar taake beech mein khali jagah na aaye
$("#track").innerHTML += $("#track").innerHTML;

// Mouse parallax
$("#home").addEventListener("mousemove", function (e) {
  var x = (e.clientX / innerWidth - .5) * 18, y = (e.clientY / innerHeight - .5) * 18;
  $("#orbit").style.transform = "translate(" + x + "px," + y + "px)";
});

// Reveal + counters
var io = new IntersectionObserver(function (es) {
  es.forEach(function (e) {
    if (!e.isIntersecting) return;
    e.target.classList.add("show");
    e.target.querySelectorAll("[data-w]").forEach(function (b) { b.style.width = b.dataset.w + "%"; });
    e.target.querySelectorAll("[data-n]").forEach(function (b) {
      var n = +b.dataset.n, i = 0;
      if (!n) { b.textContent = "0"; return; }
      var t = setInterval(function () {
        b.textContent = ++i; if (i >= n) { clearInterval(t); if (n >= 10) b.textContent = n + "+"; }
      }, 120);
    });
    io.unobserve(e.target);
  });
}, { threshold: .15 });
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