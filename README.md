# Shakyamuni Lockman & Sons — One-page boutique website

A lightweight, one-page website for the jewellery boutique in New Road, Kathmandu.
The site is plain HTML, CSS, and JavaScript, so it can be hosted directly by GitHub Pages.

## Website sections

- Boutique introduction
- Personal appointment call to action
- Signature gold, diamond, silver, bridal, and jewellery selections
- Automatically updated gold and silver market reference
- Telephone, email, address, and embedded map

The website intentionally avoids social-media promotion and campaign-style messaging.

## Gold and silver rates

`rates.json` is the only rate file used by the browser. It keeps the public website fast and
works without exposing a private API key or requiring a JavaScript framework.

A GitHub Actions workflow runs every 30 minutes and calls:

`https://api.fenegosida.org/api/website/v1/Dashboard/today`

The workflow parses the public FENEGOSIDA market response and replaces `rates.json` when
prices change. The browser automatically reloads that JSON when a visitor opens the page.

### Market-rate fields

- `fineGold.tenGram`: hallmark gold per 10 grams
- `fineGold.tola`: hallmark gold per tola
- `silver.tenGram`: fine silver per 10 grams
- `silver.tola`: fine silver per tola
- `yesterday`: previous displayed market values
- `updatedAt`: source timestamp

The rates are market references only. Final jewellery pricing is confirmed with the boutique
because it may vary with craftsmanship, stone quality, making charges, and certification.

## GitHub Pages deployment

1. Create a GitHub repository and push this folder.
2. Open **Settings → Pages**.
3. Set **Source** to **Deploy from a branch**.
4. Select the `main` branch and `/ (root)` folder.
5. Save. GitHub Pages will publish the `index.html` page.

If the repository uses `master` instead of `main`, choose `master`.

## Automatic rate updates

The workflow is stored at:

`.github/workflows/update-rates.yml`

Repository Actions require write permission. If an automatic commit is not created:

1. Open **Settings → Actions → General**.
2. Under **Workflow permissions**, select **Read and write permissions**.
3. Save.

The workflow can also be started manually from **Actions → Update Nepal Gold and Silver Rates → Run workflow**.

To test the updater locally on Windows:

```powershell
python scripts/update_rates.py
```

## Business details

- Shakyamuni Lockman & Sons
- New Road Complex, New Road, Kathmandu, Nepal
- Phone: +977-1-5349682
- Email: shakyamunilmas@gmail.com

The map and phone/email links use the real details supplied for the boutique.
