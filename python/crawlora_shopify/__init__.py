"""Typed Shopify client for the Crawlora hosted API."""

from .platform import ShopifyClient, AsyncShopifyClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = ShopifyClient
AsyncClient = AsyncShopifyClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Shopify'
PLATFORM = 'shopify'
CONTRACT_REVISION = 'sha256:cf95a449d5b0d49054d27c9e840c277a99ab67a05805eaf230c5704817ba60b3'

__all__ = [
    "ShopifyClient", "AsyncShopifyClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
