# Store Label Printer inside Shopify

A private Shopify app for one store. It opens inside the Shopify admin, reads products live and prints the same labels as the offline file. It has no server, no token to copy, and can only read products and stock.

## Set up, one time

You need a Shopify dev account, and permission from the store owner to install the app.

1. In the [Dev Dashboard](https://dev.shopify.com/dashboard), create an app named **Store Label Printer**.
2. Open the app's settings and copy the **Client ID**. It is public. Do not copy the client secret: this app does not use it.
3. The Client ID is in `shopify-app/shopify.app.toml`. If it changes, run `python3 build.py`, then commit and push.
4. On a computer with [Node.js](https://nodejs.org), run this in the `shopify-app` folder and sign in when the browser opens:

   ```
   npx @shopify/cli@latest app deploy
   ```

5. In the Dev Dashboard, choose **custom distribution** for the app and enter the store's `.myshopify.com` address. Open the install link it gives you while signed in to that store.
6. In Shopify, open **Apps**, then **Store Label Printer**.

## Good to know

- Everyone who uses the app needs permission to see products in Shopify.
- Supplier codes do not come from Shopify. Load the weekly Excel file once to add them.
- To bring over edits and settings from the offline file, use **Save backup** there and **Load backup** here.
- The page is served by GitHub Pages from `docs/`. It holds no product data and no keys.
