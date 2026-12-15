import { ShopifyClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ShopifyClient({ apiKey });

  const store = await client.store({ url: "https://www.allbirds.com" });
  console.log("store", store);
  const products = await client.products({ url: "https://www.allbirds.com", limit: 3 });
  console.log("products", products);
