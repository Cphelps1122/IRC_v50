# Utility Analytics Dashboard for Dialysis Centers

This is a Streamlit dashboard for internal utility analysts managing utility bills across dialysis centers.

Your live Google Sheet URL is already inserted in `config.py`:

```python
GOOGLE_SHEET_URL = "https://docs.google.com/spreadsheets/d/1_4coHOmEkzY9cLYRtqmnUJ51LuqeY6yz/edit?gid=910919948#gid=910919948"
GOOGLE_SHEET_GID = "910919948"
```

No one has to paste the sheet link inside the app.

---

## What the dashboard includes

1. **AI Insights Center / Home** – highest-priority automated insights and estimated financial impact.
2. **Operations Command Center** – portfolio KPIs, top changes, and trend charts.
3. **Exception Center** – sortable/filterable alerts by state, property, utility, and month.
4. **Property Scorecard** – property-level utility trends, billing history, AI explanation, and notes.
5. **Portfolio Benchmarking** – compare centers using cost/treatment and usage/treatment.
6. **Geographic View** – state-level map and geographic drilldown.

---

## Expected data columns

The app is built for your current sheet structure:

- Property Name
- Provider
- Street
- City
- State
- Zip Code
- # Treatments
- Utility
- Meter #
- Unit of Measure
- Acct Number
- Billing Date
- Month
- Year
- Billing Period
- Number Days Billed
- Due Date
- Read period
- Previous Reading
- Current Reading
- Usage
- $ Amount

---

## Deploy on Streamlit Community Cloud

1. Upload this repo to GitHub.
2. Go to Streamlit Community Cloud.
3. Create a new app from your GitHub repo.
4. Set **Main file path** to:

```text
app.py
```

5. Deploy.

The app will automatically use the sheet URL in `config.py`.

---

## Run locally

From the same folder as `app.py`, run:

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## Live Google Sheet behavior

This version is set up for live Google Sheet reading:

- Google Sheet is the default data source.
- The Google Sheet loader is intentionally **not cached**.
- The app adds a cache-busting timestamp to the Google CSV request.
- The dashboard auto-refreshes every 30 seconds using `streamlit-autorefresh`.
- The sidebar still lets you switch to sample/upload mode if you need to troubleshoot.

For this to work, your sheet must be shared as:

```text
Anyone with the link can view
```

If the app cannot load the sheet, check that the `gid` in `config.py` matches the tab containing the data.

---

## Alert rules

Default V1 rules:

- **Critical:** cost, usage, or cost/treatment increase greater than 20%.
- **Review:** increase between 10% and 20%.
- **Cost Up / Usage Flat:** possible rate, fee, or billing adjustment.
- **Usage Up / Treatments Flat:** possible leak, meter issue, equipment issue, or unusual operations.
- **Missing/Late Bill:** last bill date is more than 45 days ago.

These thresholds can be changed in `utils/alerts.py`.

---

## Notes

The analyst notes box currently saves only for the active session. For a production multi-user version, connect notes to Google Sheets, Airtable, Supabase, or another database.
