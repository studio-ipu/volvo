/**
 * On listing pages only: if you picked photos in manage-photos.html (localStorage),
 * preview that selection before you replace js/gallery-config.js.
 */
(function () {
  const KEY = "volvo_gallery_selection_v1";
  const gallery = document.getElementById("gallery");
  if (!gallery || !window.GALLERY_IMAGES) return;

  let list;
  try {
    list = JSON.parse(localStorage.getItem(KEY) || "null");
  } catch {
    return;
  }
  if (!Array.isArray(list) || !list.length) return;

  window.GALLERY_IMAGES = list;
  gallery.innerHTML = "";
})();