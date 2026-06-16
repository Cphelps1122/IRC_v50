"""
Utility Dashboard connection settings.

Your Google Sheet URL has already been inserted.
After this is deployed, the dashboard automatically reads the live sheet.
No one needs to paste a link inside the app.
"""

DATA_SOURCE = "Google Sheet"

# Live Google Sheet source
GOOGLE_SHEET_URL = "https://docs.google.com/spreadsheets/d/1_4coHOmEkzY9cLYRtqmnUJ51LuqeY6yz/edit?gid=910919948#gid=910919948"

# Optional backup if you prefer to use just the ID.
GOOGLE_SHEET_ID = "1_4coHOmEkzY9cLYRtqmnUJ51LuqeY6yz"

# Your Google Sheet tab. Public CSV loading uses the GID below, so this is mostly
# for private/service-account mode later.
GOOGLE_WORKSHEET = "Property"

# The gid from your provided sheet URL.
GOOGLE_SHEET_GID = "910919948"

# Dashboard auto-refresh interval. 30 seconds is a good balance for live updates.
AUTO_REFRESH_SECONDS = 30
