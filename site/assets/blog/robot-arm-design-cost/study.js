(() => {
  "use strict";
  const card = document.getElementById("arm-cost");
  const form = card.querySelector("form");
  const rows = card.querySelector("[data-results]").children;
  const status = form.querySelector(".arm-live");
  const dollars = (value, places = 0) => value.toLocaleString("en-US", {
    style: "currency", currency: "USD", minimumFractionDigits: places, maximumFractionDigits: places
  });

  function minutes(value) {
    const rounded = Math.round(value);
    return Math.floor(rounded / 60) + "h " + (rounded % 60) + "m";
  }

  function compare(difference) {
    if (Math.abs(difference) < 0.005) return "the same as";
    const amount = Math.abs(difference);
    return dollars(amount, amount < 1 ? 2 : 0) + (difference > 0 ? " less than" : " more than");
  }

  function read(name) {
    const field = form.elements.namedItem(name);
    const value = Number.isFinite(field.valueAsNumber) ? field.valueAsNumber : Number(field.defaultValue);
    return Math.min(Number(field.max), Math.max(Number(field.min), value));
  }

  function render() {
    for (const input of form.querySelectorAll("input[type=range]")) {
      const suffix = ["paid", "redraw"].includes(input.name) ? "%" : " min";
      const text = input.name === "usage" ? (read("usage") / 100).toFixed(2) + "×" : input.value + suffix;
      input.parentElement.querySelector("output").value = text;
      input.setAttribute("aria-valuetext", text);
    }
    const perMinute = read("rate") / 60;
    const paid = read("paid") / 100;
    const usage = read("usage") / 100;
    const redraw = read("redraw") / 100;
    const repair = read("repair");

    // The two assisted cases share 135 minutes outside initial geometry and assembly.
    // A redraw adds the full 130-minute manual build after the repair attempt.
    function estimate(active, wait, fee) {
      const labor = (active + paid * wait) * perMinute;
      return { elapsed: active + wait, labor, fee, total: labor + fee };
    }
    const manual = estimate(280, 0, 0);
    const chat = estimate(135 + read("modeling"), 5, read("fee"));
    const beitlab = estimate(135 + repair + 130 * redraw, 2900.357 / 60 * usage, 23.0993156 * usage);
    const results = [manual, chat, beitlab];
    const scale = 100 / Math.max(...results.map(result => result.total));

    results.forEach(({ elapsed, labor, fee, total }, index) => {
      const row = rows[index];
      const [work, tools] = row.querySelectorAll("i");
      row.querySelector("b").textContent = dollars(total);
      work.style.width = labor * scale + "%";
      tools.style.width = fee * scale + "%";
      row.querySelector("small").textContent = minutes(elapsed) + " elapsed · " +
        dollars(labor, 2) + " labor · " + dollars(fee, 2) + " tools";
    });

    const threshold = repair + (chat.total - beitlab.total) / perMinute;
    const limit = threshold < 0
      ? "Standalone AI costs less even with no repair time."
      : "Beitlab breaks even with standalone AI at about " + Math.round(threshold) + " minutes of draft repair.";
    status.textContent = (redraw ? "On average, Beitlab AI" : "Beitlab AI") + " costs " +
      compare(manual.total - beitlab.total) + " manual CAD and " +
      compare(chat.total - beitlab.total) + " standalone AI. " + limit;
  }

  form.addEventListener("submit", event => event.preventDefault());
  form.addEventListener("input", render);
  form.addEventListener("change", event => {
    const field = event.target;
    if (field.type === "number") field.value = read(field.name).toFixed(2);
    render();
  });
  form.addEventListener("reset", () => requestAnimationFrame(render));
  form.hidden = false;
  render();
})();
