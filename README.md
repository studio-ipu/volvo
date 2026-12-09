# Volvo V70 — sale mini-site

Static site for QR-code visitors: language gate → English or German listing with photos.

## Open locally (easiest on Mac)

**Double-click** `Open Website.command` in Finder (inside this `Volvo add` folder).

It starts a tiny web server and opens **http://127.0.0.1:8888/** in your browser. Leave the Terminal window open while you browse.

### Or in Terminal

```bash
cd "/Users/mbook-m4/Documents/ai-chat/just chat/Volvo add"
python3 -m http.server 8888
```

Then open **http://127.0.0.1:8888/** in the browser (not `localhost` with a random port unless you started the server yourself).

> **Note:** Opening `index.html` directly from Finder sometimes works, but photos and the gallery are more reliable through the local server above.

## QR code

Point your QR code at the **public URL** of `index.html`, for example:

- `https://your-domain.com/volvo/`  
- or a free host (Netlify Drop, GitHub Pages, etc.) uploading this entire `Volvo add` folder.

## Structure

| File | Purpose |
|------|---------|
| `index.html` | Header, hero photo, EN / DE choice |
| `en.html` | English listing |
| `de.html` | German listing |
| `pictures/` | Car photos |
| `css/styles.css` | Styles |
| `js/gallery.js` | Photo lightbox |

## Contact form (Netlify)

Submissions use **Netlify Forms** on your live site. In Netlify → **Forms** → **Form notifications**, set email to **volvotogo@gmail.com**. Redeploy after HTML changes.

To shrink photos before upload: `python3 scripts/compress-images.py`

## Remove photos from the site

Edit **`js/gallery-config.js`**: delete the lines for any `IMG_xxxx.jpeg` you don’t want shown. You can also delete those files from `pictures/`.