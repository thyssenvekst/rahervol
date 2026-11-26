/* Uta Hervol – Website. Ohne JavaScript ist alles sichtbar und bedienbar. */
(function () {
  "use strict";

  // Kopf: feine Linie, sobald gescrollt wird
  var kopf = document.querySelector("[data-kopf]");
  function kopfZustand() { if (kopf) kopf.classList.toggle("gescrollt", window.scrollY > 8); }
  window.addEventListener("scroll", kopfZustand, { passive: true });
  kopfZustand();

  // Mobiles Menü
  var knopf = document.querySelector("[data-menue-knopf]");
  var menue = document.querySelector("[data-menue]");
  var text = document.querySelector("[data-menue-text]");
  function setzeMenue(offen) {
    if (!knopf || !menue) return;
    knopf.setAttribute("aria-expanded", String(offen));
    menue.hidden = !offen;
    document.body.classList.toggle("menue-offen", offen);
    if (text) text.textContent = offen ? "Schließen" : "Menü";
    if (offen) { var erster = menue.querySelector("a"); if (erster) erster.focus(); }
  }
  if (knopf && menue) {
    knopf.addEventListener("click", function () { setzeMenue(knopf.getAttribute("aria-expanded") !== "true"); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && knopf.getAttribute("aria-expanded") === "true") { setzeMenue(false); knopf.focus(); }
    });
    window.matchMedia("(min-width: 1024px)").addEventListener("change", function (m) { if (m.matches) setzeMenue(false); });
  }

  // Seitenindex (Rechtsgebiete): aktives Kapitel markieren
  var indexLinks = document.querySelectorAll(".seitenindex a");
  if (indexLinks.length && "IntersectionObserver" in window) {
    var beobachter = new IntersectionObserver(function (eintraege) {
      eintraege.forEach(function (e) {
        if (!e.isIntersecting) return;
        indexLinks.forEach(function (a) { a.classList.toggle("aktiv", a.getAttribute("href") === "#" + e.target.id); });
      });
    }, { rootMargin: "-40% 0px -55% 0px" });
    document.querySelectorAll(".kapitel[id]").forEach(function (k) { beobachter.observe(k); });
  }

  if (!window.gsap) return;
  var gsap = window.gsap, ST = window.ScrollTrigger;
  if (ST) gsap.registerPlugin(ST);

  gsap.matchMedia().add("(prefers-reduced-motion: no-preference)", function () {
    // Auftritt beim Laden: Kopfzeilen der Seite, einmal
    var tl = gsap.timeline({ defaults: { ease: "expo.out", duration: 1 } });
    tl.from("[data-auftritt]", { y: 22, autoAlpha: 0, stagger: 0.09, clearProps: "transform,opacity,visibility" }, 0.05);
    gsap.utils.toArray("[data-bild-auftritt]").forEach(function (el) {
      var img = el.querySelector("img");
      var start = function () {
        gsap.fromTo(el, { clipPath: "inset(0 0 100% 0)" }, { clipPath: "inset(0 0 0% 0)", duration: 1.2, ease: "expo.out", clearProps: "clipPath" });
        if (img) gsap.fromTo(img, { scale: 1.08 }, { scale: 1, duration: 1.6, ease: "expo.out", clearProps: "transform" });
      };
      if (!ST || ST.isInViewport(el, 0.05)) start();
      else ST.create({ trigger: el, start: "top 85%", once: true, onEnter: start });
    });

    // Zurückhaltend beim Scrollen: nur was noch nicht sichtbar ist, einmal
    if (ST) {
      gsap.utils.toArray("[data-reveal]").forEach(function (el) {
        if (ST.isInViewport(el, 0.05)) return;
        gsap.from(el, { y: 24, autoAlpha: 0, duration: 0.9, ease: "power3.out", clearProps: "transform,opacity,visibility",
          scrollTrigger: { trigger: el, start: "top 88%", once: true } });
      });
    }

    // Sicherung: läuft der Bildaufbau nicht, steht nach 2 s alles im Endzustand
    setTimeout(function () { if (tl.progress() < 1) tl.progress(1); }, 2000);
  });
})();
