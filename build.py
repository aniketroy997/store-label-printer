"""Build both versions of the app from src/index.html and the libraries in vendor/.

Store Label Printer.html     the offline file, opened by double-clicking
docs/index.html              the page that Shopify shows inside its admin, served by GitHub Pages
"""
import tomllib
from pathlib import Path

root = Path(__file__).parent
libs = "".join(
    "<script>" + (root / "vendor" / name).read_text(encoding="utf-8").replace("</script", "<\\/script") + "</script>\n"
    for name in ("jspdf.umd.min.js", "xlsx.full.min.js")
)
page = (root / "src/index.html").read_text(encoding="utf-8")
assert page.count("@@LIB@@") == 1 and page.count("@@SHOPIFY@@") == 1


def build(target, head):
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page.replace("@@SHOPIFY@@", head).replace("@@LIB@@", libs), encoding="utf-8")
    print("Built", target.relative_to(root))


build(root / "Store Label Printer.html", "")
# The client ID is public. The client secret is not needed and must never be added here
client_id = tomllib.loads((root / "shopify-app/shopify.app.toml").read_text(encoding="utf-8"))["client_id"]
build(
    root / "docs/index.html",
    f'<meta name="shopify-api-key" content="{client_id}">'
    '<script src="https://cdn.shopify.com/shopifycloud/app-bridge.js"></script>',
)
