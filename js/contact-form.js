(function () {
  const form = document.getElementById("contact-form");
  if (!form) return;

  const status = document.getElementById("form-status");
  const lang = document.documentElement.lang === "de" ? "de" : "en";
  const messages = {
    en: {
      sending: "Sending…",
      success: "Thanks! Your message was sent. I’ll reply to your email soon.",
      error:
        "Could not send. Please email volvotogo@gmail.com directly, or try again in a moment.",
      timeout: "Sending took too long. Please try again or email volvotogo@gmail.com.",
    },
    de: {
      sending: "Wird gesendet…",
      success: "Danke! Ihre Nachricht wurde gesendet. Ich antworte per E-Mail.",
      error:
        "Senden fehlgeschlagen. Bitte direkt an volvotogo@gmail.com schreiben oder später erneut versuchen.",
      timeout:
        "Das dauert zu lange. Bitte erneut versuchen oder volvotogo@gmail.com nutzen.",
    },
  };
  const t = messages[lang];

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const btn = form.querySelector('button[type="submit"]');
    btn.disabled = true;
    if (status) {
      status.hidden = false;
      status.className = "form-status form-status--pending";
      status.textContent = t.sending;
    }

    const controller = new AbortController();
    const timeoutId = window.setTimeout(() => controller.abort(), 20000);

    try {
      const body = new URLSearchParams(new FormData(form)).toString();
      const res = await fetch("/", {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body,
        signal: controller.signal,
      });

      if (!res.ok) throw new Error("submit failed");

      form.reset();
      if (status) {
        status.className = "form-status form-status--success";
        status.textContent = t.success;
      }
    } catch (err) {
      if (status) {
        status.className = "form-status form-status--error";
        status.textContent =
          err instanceof DOMException && err.name === "AbortError" ? t.timeout : t.error;
      }
    } finally {
      window.clearTimeout(timeoutId);
      btn.disabled = false;
    }
  });
})();