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

  // first-open intro: hand each visible piece a place in the drawing order, then start.
  // Only a click or a key press skips it; scrolling or resting a hand on the trackpad no longer cuts it short.
  function runIntro() {
    var sel = ".bar .name, .bar nav a, .bar .switch, .marquee .m-tile, .row a, .row-img, .row-title, " +
      ".about h1, .about p, .about .contact li, .about .portrait, " +
      ".p-hero, .p-title h1, .p-title .dek, .p-title .stats > div, .p-nav li, .p-main section > *, .more h2, .foot > *";
    var n = 0, vh = window.innerHeight;
    document.querySelectorAll(sel).forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.bottom > 0 && r.top < vh && r.width > 0) { el.style.setProperty("--i", n++); el.classList.add("m-on"); }
    });
    function done() {
      root.classList.remove("intro", "intro-go");
      document.querySelectorAll(".m-on").forEach(function (el) { el.classList.remove("m-on"); el.style.removeProperty("--i"); });
      ["click", "keydown"].forEach(function (t) { window.removeEventListener(t, done, true); });
    }
    requestAnimationFrame(function () { root.classList.add("intro-go"); });
    setTimeout(done, Math.min(n, 22) * 60 + 1300);
    ["click", "keydown"].forEach(function (t) { window.addEventListener(t, done, true); });
  }
  if (root.classList.contains("intro")) runIntro();
  else if (root.hasAttribute("data-intro-pending")) {
    // opened in a background tab: draw it in when the tab is first looked at
    document.addEventListener("visibilitychange", function wake() {
      if (document.visibilityState !== "visible") return;
      document.removeEventListener("visibilitychange", wake);
      root.removeAttribute("data-intro-pending");
      root.classList.add("intro");
      runIntro();
    });
  }

  // scrolling strips: driven by a saved clock, so a refresh or a new page picks up exactly where it was
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
    document.querySelectorAll(".marquee .m-track").forEach(function (track) {
      var box = track.closest(".marquee");
      var key = "strip:" + (track.closest(".more") ? "more" : "home");
      var cs = getComputedStyle(track);
      var dur = (parseFloat(cs.animationDuration) || 60) * 1000;
      var gap = parseFloat(cs.columnGap) || 0;
      var st = null;
      try { st = JSON.parse(sessionStorage.getItem(key) || "null"); } catch (e) {}
      if (!st || typeof st.off !== "number") st = { off: 0, base: Date.now(), paused: false };
      if (st.paused) { st.paused = false; st.base = Date.now(); }
      function save() { try { sessionStorage.setItem(key, JSON.stringify(st)); } catch (e) {} }
      save();
      track.style.animation = "none";
      var half = 0;
      function measure() { half = track.scrollWidth / 2 + gap / 2; }
      measure();
      window.addEventListener("resize", measure);
      function elapsed() { return st.paused ? st.off : st.off + (Date.now() - st.base); }
      function frame() {
        if (half > 0) {
          var x = (elapsed() / dur * half) % half;
          track.style.transform = "translate3d(" + (-x).toFixed(1) + "px,0,0)";
        }
        requestAnimationFrame(frame);
      }
      frame();
      function pause() { if (!st.paused) { st.off = elapsed(); st.paused = true; save(); } }
      function resume() { if (st.paused) { st.paused = false; st.base = Date.now(); save(); } }
      box.addEventListener("mouseenter", pause);
      box.addEventListener("mouseleave", resume);
      box.addEventListener("focusin", pause);
      box.addEventListener("focusout", resume);
    });
  }
  root.classList.remove("strip-wait");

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
