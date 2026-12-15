import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class ShopifyClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-shopify-js/0.1.0" });
    this["collections"] = (...args) => this.request("shopify-collections", ...args);
    this["collectionProducts"] = (...args) => this.request("shopify-collection-products", ...args);
    this["pages"] = (...args) => this.request("shopify-pages", ...args);
    this["page"] = (...args) => this.request("shopify-page", ...args);
    this["products"] = (...args) => this.request("shopify-products", ...args);
    this["product"] = (...args) => this.request("shopify-product", ...args);
    this["productRecommendations"] = (...args) => this.request("shopify-product-recommendations", ...args);
    this["searchSuggest"] = (...args) => this.request("shopify-search-suggest", ...args);
    this["sitemapUrls"] = (...args) => this.request("shopify-sitemap-urls", ...args);
    this["sitemaps"] = (...args) => this.request("shopify-sitemaps", ...args);
    this["store"] = (...args) => this.request("shopify-store", ...args);
  }
}

export { ShopifyClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default ShopifyClient;
