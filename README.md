# Store Label Printer

An offline app that prints barcode price labels from a weekly sales report or live from Shopify. It is one HTML file with no install. It works without internet; only the live connection needs it.

## Use it

1. Download `Store Label Printer.html` and double-click it to open it in Chrome or Edge.
2. Load the weekly sales report (`.xlsx` or `.csv`).
3. Search for a product, set the quantity and click **Add**.
4. Click **Print labels** and print at 100%.

The report needs the columns `SKU`, `Products`, `Barcode`, and a `Compare at Price` or `Retail Price`. `Supplier Code`, `VENDOR` and `Available` are used when present.

## What it does

- **Edit** changes any line of a product's label. Edits are kept when a new weekly file is loaded.
- **Add a product that is not in the file** makes a label from scratch.
- **Turn on or off** shows or hides any line, for all labels or for one product. Items in the print list can be switched off too.
- **Customize label** changes wording, text sizes, barcode size, and the order, side and boldness of each line, for all labels.
- **Customize this page** changes the title, logo, colours and how often products update.
- **Use standard** puts back the tested alignment for the chosen paper.
- **Fill the sheet** tops up the list to a full page.
- **Backup** saves edits, added products, print list and settings, to move them to another computer.

Products and edits are stored in the browser on that computer. The app only contacts Shopify or Stockie, and only after you connect one.

## Live products

Under **Live products**, connect one of these:

| Source | Gives | Needs |
|---|---|---|
| Shopify Storefront API | Names, SKUs, barcodes, prices, compare at prices, stock | Free Headless sales channel, its **public** access token, and products added to that channel |
| Stockie API | Names, SKUs, barcodes, stock. No prices | Stockie Pro Plus and a key with read inventory only |

- Shopify refreshes on opening and every 10 minutes, and checks prices again just before printing. Stockie refreshes every 30 minutes.
- Supplier codes, and products the live source does not have, stay as they are in the last Excel file.
- The token or key is saved in that browser only. It is not in the backup file. Never commit one here.

## Sticker paper

| Paper | Printer |
|---|---|
| Uline S-10433 sheet, 1 x 1 in, 80 per page | Laser, such as Xerox WorkCentre 7775 |
| Uline S-12995 roll, 1 x 1 in | Dymo LabelWriter Wireless or 400 series |
| Uline S-21838 or Dymo 1738595 roll, 3/4 x 2 1/2 in | Dymo LabelWriter Wireless or 400 series |
| Uline S-23719 roll, 1 x 2 1/8 in | Dymo LabelWriter Wireless or 400 series |
| Avery 5160 and 5163 sheets | Laser or inkjet |
| Other rolls and sheets | Enter the sizes |

## Inside Shopify

The same app can run inside the Shopify admin as a private app, with live products and no token. See [shopify-app/README.md](shopify-app/README.md).

## Change the app

Edit `src/index.html`, then run `python3 build.py`. It builds the offline file and `docs/index.html`, the page used inside Shopify. The libraries in `vendor/` are jsPDF 2.5.1 (MIT) and SheetJS 0.18.5 (Apache 2.0).
