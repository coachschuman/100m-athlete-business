// Lightweight client-only behavior: form validation + a fake submit handler.
// Wire this to a real backend (Formspree, Resend, ConvertKit, your own API)
// when you're ready to take live applications.

(() => {
  const form = document.getElementById("apply-form");
  const note = document.getElementById("form-note");
  if (!form || !note) return;

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    note.hidden = false;
    note.classList.remove("error");

    const data = new FormData(form);
    const required = ["name", "email", "role", "years", "why"];
    const missing = required.filter((k) => !String(data.get(k) ?? "").trim());
    if (missing.length) {
      note.classList.add("error");
      note.textContent = `Please fill in: ${missing.join(", ")}.`;
      return;
    }

    const payload = Object.fromEntries(data.entries());
    console.log("application", payload);
    note.textContent = "Application received. We'll email you within 48 hours.";
    form.reset();
  });
})();
