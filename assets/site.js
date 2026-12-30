// Light/dark switch, project strip controls, section highlighting, missing-image placeholders.
(function () {
  var root = document.documentElement;

  // theme (the initial value is set inline in <head> to avoid a flash)
  var sw = document.querySelector(".switch");
  function label() {
    if (!sw) return;
    var dark = root.getAttribute("data-theme") === "dark";
    sw.setAttribute("aria-pressed", dark ? "true" : "false");
    sw.querySelector(".lbl").textContent = dark ? "Dark" : "Light";
  }
  if (sw) {
    label();
    sw.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("theme", next); } catch (e) {}
      label();
    });
  }

  // images: show the expected filename until the photo exists
  document.querySelectorAll("img[data-ph]").forEach(function (img) {
    function swap() {
      var box = document.createElement("div");
      box.className = "ph";
      box.innerHTML = "<span>" + img.getAttribute("data-ph") + "</span>";
      img.replaceWith(box);
    }
    if (img.complete && img.naturalWidth === 0) swap();
    else img.addEventListener("error", swap);
  });

  // project strip
  var strip = document.querySelector(".strip");
  if (strip) {
    var tiles = strip.querySelectorAll(".tile");
    var prev = document.querySelector("[data-prev]");
    var next = document.querySelector("[data-next]");
    var count = document.querySelector("[data-count]");
    function current() {
      var best = 0, d = Infinity;
      tiles.forEach(function (t, i) {
        var off = Math.abs(t.offsetLeft - tiles[0].offsetLeft - strip.scrollLeft);
        if (off < d) { d = off; best = i; }
      });
      return best;
    }
    function update() {
      var i = current();
      if (count) count.textContent = (i + 1) + " of " + tiles.length;
      if (prev) prev.disabled = strip.scrollLeft < 4;
      if (next) next.disabled = strip.scrollLeft + strip.clientWidth > strip.scrollWidth - 4;
    }
    function go(dir) {
      var i = Math.max(0, Math.min(tiles.length - 1, current() + dir));
      strip.scrollTo({ left: tiles[i].offsetLeft - tiles[0].offsetLeft, behavior: "smooth" });
    }
    if (prev) prev.addEventListener("click", function () { go(-1); });
    if (next) next.addEventListener("click", function () { go(1); });
    strip.addEventListener("scroll", function () { window.requestAnimationFrame(update); }, { passive: true });
    strip.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); go(1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); go(-1); }
    });
    update();
  }

  // section menu highlight on project pages
  var links = document.querySelectorAll(".p-nav a");
  if (links.length && "IntersectionObserver" in window) {
    var map = {};
    links.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          links.forEach(function (a) { a.classList.remove("on"); });
          var a = map[en.target.id]; if (a) a.classList.add("on");
        }
      });
    }, { rootMargin: "-20% 0px -70% 0px" });
    document.querySelectorAll(".p-main section[id]").forEach(function (s) { io.observe(s); });
  }
})();
