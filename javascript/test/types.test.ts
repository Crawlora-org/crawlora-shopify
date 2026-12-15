import { ShopifyClient } from "../src/index.js";

const client = new ShopifyClient({ apiKey: "test-key" });
void client.collections({"url": "sample"});
void client.request("shopify-collections", {"url": "sample"});
const streamResponse: Promise<Response> = client.request("shopify-collections", {"url": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("shopify-collections", {"url": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.collections({"url": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("shopify-collections", {"url": "sample", "page": 1, "limit": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("shopify-collections", {"url": "sample"}, { responseType: "text" });
void rawText;



// @ts-expect-error The selected operation requires its documented params.
void client.collections();
