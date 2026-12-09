(function () {
  const gallery = document.getElementById("gallery");
  const files = window.GALLERY_IMAGES;
  if (!gallery || !files?.length) return;

  const lang = document.documentElement.lang === "de" ? "de" : "en";
  const label = lang === "de" ? "Foto" : "Photo";

  files.forEach((file, idx) => {
    const a = document.createElement("a");
    a.href = `pictures/${file}`;
    a.dataset.index = String(idx);
    const im = document.createElement("img");
    im.src = `pictures/${file}`;
    im.alt = `Volvo V70 — ${label} ${idx + 1}`;
    im.loading = idx < 4 ? "eager" : "lazy";
    a.appendChild(im);
    gallery.appendChild(a);
  });
})();