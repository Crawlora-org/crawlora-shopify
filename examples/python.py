import os

from crawlora_shopify import ShopifyClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ShopifyClient(api_key=api_key) as client:
    store = client.store(url='https://www.allbirds.com')
    print('store', store)
    products = client.products(url='https://www.allbirds.com', limit=3)
    print('products', products)
