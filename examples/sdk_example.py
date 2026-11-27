"""ASOS scraper API: DataGuru Python SDK example.

Runs DataGuru's ASOS APIs and prints the JSON they return:
  - ASOS Product Details: $0.0022 per successful request ($2.20 per 1,000)
  - ASOS Product Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py asos-product-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def asos_product_details(dg):
    """ASOS Product Details: Get product details from an ASOS product URL, including price and discount, stock per size, colour, description, fit and care information, materials, ratings and recent reviews, and images."""
    return dg.call(
        "asos-product-details",
        product_url="https://www.asos.com/us/collusion/collusion-wide-leg-chambray-denim-jeans-in-rinse-wash/prd/210425806",
    )


def asos_product_search(dg):
    """ASOS Product Search: Search ASOS by keyword and get matching fashion products with titles, brands, prices and discounts, colours, images and selling-fast flags."""
    return dg.call(
        "asos-product-search",
        query="wide leg jeans",
    )


EXAMPLES = {
    "asos-product-details": asos_product_details,
    "asos-product-search": asos_product_search,
}
DEFAULT = ['asos-product-details', 'asos-product-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
