import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class ShopifyClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collections(params: OperationParamsMap["shopify-collections"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionProducts(params: OperationParamsMap["shopify-collection-products"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pages(params: OperationParamsMap["shopify-pages"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  page(params: OperationParamsMap["shopify-page"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  products(params: OperationParamsMap["shopify-products"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  product(params: OperationParamsMap["shopify-product"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productRecommendations(params: OperationParamsMap["shopify-product-recommendations"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchSuggest(params: OperationParamsMap["shopify-search-suggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sitemapUrls(params: OperationParamsMap["shopify-sitemap-urls"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sitemaps(params: OperationParamsMap["shopify-sitemaps"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  store(params: OperationParamsMap["shopify-store"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collections(params: OperationParamsMap["shopify-collections"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionProducts(params: OperationParamsMap["shopify-collection-products"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pages(params: OperationParamsMap["shopify-pages"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  page(params: OperationParamsMap["shopify-page"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  products(params: OperationParamsMap["shopify-products"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  product(params: OperationParamsMap["shopify-product"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productRecommendations(params: OperationParamsMap["shopify-product-recommendations"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchSuggest(params: OperationParamsMap["shopify-search-suggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sitemapUrls(params: OperationParamsMap["shopify-sitemap-urls"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sitemaps(params: OperationParamsMap["shopify-sitemaps"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  store(params: OperationParamsMap["shopify-store"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  collections(...args: OperationRequestArgs<"shopify-collections">): Promise<OperationResponseMap["shopify-collections"]>;
  collectionProducts(...args: OperationRequestArgs<"shopify-collection-products">): Promise<OperationResponseMap["shopify-collection-products"]>;
  pages(...args: OperationRequestArgs<"shopify-pages">): Promise<OperationResponseMap["shopify-pages"]>;
  page(...args: OperationRequestArgs<"shopify-page">): Promise<OperationResponseMap["shopify-page"]>;
  products(...args: OperationRequestArgs<"shopify-products">): Promise<OperationResponseMap["shopify-products"]>;
  product(...args: OperationRequestArgs<"shopify-product">): Promise<OperationResponseMap["shopify-product"]>;
  productRecommendations(...args: OperationRequestArgs<"shopify-product-recommendations">): Promise<OperationResponseMap["shopify-product-recommendations"]>;
  searchSuggest(...args: OperationRequestArgs<"shopify-search-suggest">): Promise<OperationResponseMap["shopify-search-suggest"]>;
  sitemapUrls(...args: OperationRequestArgs<"shopify-sitemap-urls">): Promise<OperationResponseMap["shopify-sitemap-urls"]>;
  sitemaps(...args: OperationRequestArgs<"shopify-sitemaps">): Promise<OperationResponseMap["shopify-sitemaps"]>;
  store(...args: OperationRequestArgs<"shopify-store">): Promise<OperationResponseMap["shopify-store"]>;
}
export { ShopifyClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default ShopifyClient;
