# Netlify form — `contact`

The form now matches [Netlify’s HTML pattern](https://docs.netlify.com/manage/forms/setup/): `name="contact"`, `netlify` attribute, normal **POST** (no JavaScript).

## After you change the form — redeploy

Netlify reads forms from your **uploaded HTML** at deploy time. You must:

1. Push to GitHub **or** drag the `Volvo add` folder to Netlify again  
2. Wait until the deploy finishes  

Until you redeploy, the old broken form is still live.

## Notification must match form name

In Netlify → **Forms** → **Form notifications**, the notification must be for form **`contact`** (not `volvo-contact`).

Email: **volvotogo@gmail.com** — status must be **Confirmed** (click the link in Netlify’s confirmation email).

## Test

1. Open **en.html** and **de.html** and submit a test on each  
2. Both should land on **sent.html** (same `action` — required when both use form name `contact`)  
3. Netlify → **Forms** → **contact** → new **Submission**  
4. Then check **volvotogo@gmail.com** (and spam)

If step 3 fails, the deploy did not include the new `index.html` hidden form + `netlify` on `en.html`.