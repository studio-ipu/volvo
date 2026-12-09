# Netlify form — why no email?

Netlify **does not email you automatically** when someone submits the form. You must turn on notifications and (for Gmail) **confirm** the address.

## Step 1 — Is the site live?

Open your real Netlify URL (e.g. `https://YOUR-SITE.netlify.app/en.html`).

If you see **“Site not found”**, the site was removed or never deployed correctly. **Drag the `Volvo add` folder to Netlify Drop again**, then retest.

## Step 2 — Do submissions arrive in Netlify?

1. [app.netlify.com](https://app.netlify.com) → your site → **Forms**
2. Submit a test message on your live site
3. Refresh **Forms** → **volvo-contact**

| What you see | Meaning |
|--------------|---------|
| **No form “volvo-contact”** | Form not detected → redeploy full folder (must include `index.html` hidden form + `data-netlify="true"` on contact form) |
| **Form exists, no new rows** | Submit failed (check browser error) or wrong site URL |
| **New submission appears** | Form works → email is a **notification** problem (steps 3–4) |

## Step 3 — Add email notification

1. **Forms** → **Form notifications** (or **Submission notifications**)
2. **Add notification** → **Email notification**
3. Choose form **volvo-contact** (or all forms)
4. Email: **volvotogo@gmail.com**

## Step 4 — Confirm Gmail (required)

Netlify sends a **one-time confirmation email** to `volvotogo@gmail.com`:

- Subject is about **confirming form notifications**
- Until you click **Confirm**, Netlify sends **zero** messages to that address
- Check **Spam** and **Promotions**

In the notifications list, the address must show **confirmed**, not **pending**.

## Step 5 — Still no mail?

- Check spam again after a real test submission
- In Netlify, open the submission — data should be there even if email failed
- [Netlify Support](https://www.netlify.com/support/) can check if Gmail is on a bounce/suppression list

## On-page success message

Green “Thanks! Your message was sent” only means the browser **posted** to Netlify. It does not prove email was configured. Always check **Forms → Submissions** in the dashboard.