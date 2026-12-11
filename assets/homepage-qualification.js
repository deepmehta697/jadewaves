(() => {
  "use strict";
  const timings = new Set([
    "Immediate requirement", "Within the next 3 months", "Within the next 6 months",
    "Exploring new suppliers", "No immediate requirement",
  ]);
  function composeNotes(technical, timing) {
    const requirement = String(technical || "").trim().slice(0, 3500);
    const timeframe = timings.has(timing) ? timing : "Not specified";
    return `Inquiry purpose: Evaluate Jade Waves as your supplier.\nPurchasing timeline: ${timeframe}.\nTechnical requirements: ${requirement || "Not provided"}`;
  }
  function init(document) {
    document.querySelectorAll("[data-supplier-qualification]").forEach((form) => {
      // The working JSON endpoint already stores/forwards notes and destination.
      // Capture phase updates those fields before the shared submission handler.
      form.addEventListener("submit", () => {
        const field = form.elements.namedItem("notes");
        if (!field) return;
        field.value = composeNotes(
          form.querySelector("[data-qualification-technical]")?.value,
          form.querySelector("[data-qualification-timing]")?.value,
        );
      }, true);
    });
  }
  if (typeof module !== "undefined" && module.exports) module.exports = {composeNotes, init};
  else init(document);
})();
