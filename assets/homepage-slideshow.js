/* Authentic photography: fixed copy, unhurried transitions, no dependencies. */
(() => {
  "use strict";
  function initHero(hero, env = window) {
    const slides = Array.from(hero.querySelectorAll("[data-hero-slide]"));
    const section = hero.closest("section");
    const controls = section?.querySelector("[data-hero-controls]");
    if (slides.length < 2 || !controls) return;
    const play = controls.querySelector("[data-hero-play]");
    const motion = env.matchMedia("(prefers-reduced-motion: reduce)");
    const doc = hero.ownerDocument;
    let active = 0, timer = null, sequence = 0;
    let playing = !motion.matches, hovering = false, visible = true, pointerIntent = null;
    const failed = new Set();

    function clear() {
      if (timer !== null) env.clearTimeout(timer);
      timer = null;
    }
    function schedule() {
      clear();
      if (playing && !hovering && visible && !doc.hidden) {
        timer = env.setTimeout(() => advance(1, false), 8000);
      }
    }
    function renderPlay() {
      play.setAttribute("aria-label", playing ? "Pause slideshow" : "Play slideshow");
      const icon = play.querySelector("[data-hero-play-icon]");
      icon.setAttribute("d", playing ? "M6 4v12M14 4v12" : "M6 3l10 7-10 7z");
      icon.setAttribute("fill", playing ? "none" : "currentColor");
      icon.setAttribute("stroke-width", playing ? "2" : "0");
    }
    function stop() {
      playing = false;
      clear();
      renderPlay();
    }
    async function load(slide) {
      slide.querySelectorAll("[data-srcset]").forEach((item) => {
        item.setAttribute("srcset", item.dataset.srcset);
        delete item.dataset.srcset;
      });
      const img = slide.querySelector("img");
      if (img.dataset.src) {
        img.src = img.dataset.src;
        delete img.dataset.src;
      }
      // Leave the last good photograph visible if an encode cannot load.
      if (img.decode) await img.decode();
      else if (!img.complete) await new Promise((resolve, reject) => {
        img.addEventListener("load", resolve, {once: true});
        img.addEventListener("error", reject, {once: true});
      });
      if (!img.naturalWidth) throw new Error("Photograph unavailable");
    }
    async function advance(direction, manual = true) {
      clear();
      if (manual) stop();
      const token = ++sequence;
      let target = active;
      do { target = (target + direction + slides.length) % slides.length; }
      while (failed.has(target) && target !== active);
      if (target === active) return;
      try { await load(slides[target]); }
      catch (_) {
        if (token !== sequence) return;
        failed.add(target);
        stop();
        section.querySelector("[data-hero-status]").textContent = "This photograph is unavailable. Please choose another.";
        return;
      }
      if (token !== sequence) return;
      if (!manual && (!playing || hovering || !visible || doc.hidden)) {
        schedule();
        return;
      }
      slides.forEach((slide, i) => {
        slide.classList.toggle("is-active", i === target);
        slide.setAttribute("aria-hidden", String(i !== target));
      });
      active = target;
      const count = `${String(active + 1).padStart(2, "0")} / ${String(slides.length).padStart(2, "0")}`;
      section.querySelector("[data-hero-count]").textContent = count;
      section.querySelector("[data-hero-caption]").textContent = slides[active].dataset.caption;
      if (manual) section.querySelector("[data-hero-status]").textContent = `${count}: ${slides[active].dataset.caption}`;
      schedule();
    }
    controls.querySelector("[data-hero-prev]").addEventListener("click", () => advance(-1));
    controls.querySelector("[data-hero-next]").addEventListener("click", () => advance(1));
    // Capture the visible button's intent before pointer focus pauses rotation.
    play.addEventListener("pointerdown", () => { pointerIntent = !playing; });
    play.addEventListener("pointercancel", () => { pointerIntent = null; });
    play.addEventListener("click", (event) => {
      playing = event.detail > 0 && pointerIntent !== null ? pointerIntent : !playing;
      pointerIntent = null;
      renderPlay();
      schedule();
    });
    // Keyboard focus stops rotation until the visitor explicitly presses Play.
    section.addEventListener("focusin", stop);
    section.addEventListener("pointerenter", () => { hovering = true; clear(); });
    section.addEventListener("pointerleave", () => { hovering = false; schedule(); });
    doc.addEventListener("visibilitychange", schedule);
    motion.addEventListener("change", () => { if (motion.matches) stop(); });
    if (env.IntersectionObserver) {
      new env.IntersectionObserver(([entry]) => {
        visible = entry.isIntersecting;
        schedule();
      }, {threshold: 0}).observe(section);
    }
    controls.hidden = false;
    renderPlay();
    schedule();
    return {advance};
  }
  if (typeof module !== "undefined" && module.exports) module.exports = {initHero};
  else document.querySelectorAll("[data-home-slideshow]").forEach((hero) => initHero(hero));
})();
