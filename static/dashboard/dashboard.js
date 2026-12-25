// Mobile par menu kholna / band karna
var sidebar = document.getElementById("sidebar");
var menuBtn = document.getElementById("menuBtn");
if (menuBtn) {
  menuBtn.addEventListener("click", function () {
    sidebar.classList.toggle("open");
  });
}

// Hare / laal messages 4 second baad khud ghayab
document.querySelectorAll(".flash").forEach(function (f) {
  setTimeout(function () {
    f.style.opacity = "0";
    setTimeout(function () { f.remove(); }, 500);
  }, 4000);
});

// Delete se pehle poochna
document.querySelectorAll("form[data-confirm]").forEach(function (f) {
  f.addEventListener("submit", function (e) {
    if (!confirm(f.dataset.confirm)) e.preventDefault();
  });
});