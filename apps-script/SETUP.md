# Google Sheet setup (once, about 3 minutes)

1. Create a new Google Sheet named `AI Paradox responses`. Rename the first tab to `responses`.
2. In the sheet: Extensions, then Apps Script. Delete the default code, paste the content of `Code.gs`, save.
3. Deploy, New deployment, type "Web app". Execute as: Me. Who has access: Anyone. Deploy and authorize.
4. Copy the web app URL. Paste it into `docs/index.html` in place of `PASTE_APPS_SCRIPT_URL_HERE`.
5. Back in the sheet: File, Share, Publish to web. Choose the `responses` tab and "Comma-separated values (.csv)". Publish and copy the link.
6. In the GitHub repo: Settings, Secrets and variables, Actions, Variables. Add `SHEET_CSV_URL` with that link.

The sheet stores only anonymous answers and the date (no time, no IP), so publishing it is safe.
