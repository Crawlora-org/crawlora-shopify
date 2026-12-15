require "json"
require "net/http"
require "uri"

module Crawlora
  module Shopify
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"shopify-collection-products": {"bodyParam": null, "bodyRequired": false, "id": "shopify-collection-products", "method": "GET", "params": [{"description": "Collection handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "mens"}, {"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum products, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}, {"description": "SSR-fallback transport only (transport_mode ssr_embedded). Allowed values: sortLTH, sortHTL, newest. Omit for the storefront's default relevancy order. Rejected as an invalid param for classic-transport stores.", "enum": ["sortLTH", "sortHTL", "newest"], "in": "query", "name": "sortBy", "type": "string", "x-example": "sortLTH"}, {"description": "Storefront-filtering transport. Allowed values: manual, best-selling, title-ascending, title-descending, price-ascending, price-descending, created-ascending, created-descending. Omit for the collection's own default order.", "enum": ["manual", "best-selling", "title-ascending", "title-descending", "price-ascending", "price-descending", "created-ascending", "created-descending"], "in": "query", "name": "sort_by", "type": "string", "x-example": "price-ascending"}, {"description": "Storefront-filtering transport. Minimum price (inclusive), in the storefront's display currency's major unit.", "in": "query", "name": "min_price", "type": "number", "x-example": 10}, {"description": "Storefront-filtering transport. Maximum price (inclusive), in the storefront's display currency's major unit.", "in": "query", "name": "max_price", "type": "number", "x-example": 100}, {"description": "Storefront-filtering transport, comma-separated. Exact product-type display strings from the storefront's own Product Type facet -- see facets.product_type in an unfiltered response for the live value set.", "in": "query", "name": "product_type", "type": "string", "x-example": "Hats,T-Shirts"}, {"description": "Storefront-filtering transport. true restricts to currently in-stock items only.", "in": "query", "name": "in_stock_only", "type": "boolean", "x-example": true}, {"description": "Storefront-filtering transport. Example dynamic variant-option filter: comma-separated exact display values for the storefront's own size option (e.g. option_size=Small,Medium). Any variant option name is accepted the same way (option_color, ...) -- see facets in an unfiltered response for the live option names/values per store.", "in": "query", "name": "option_size", "type": "string", "x-example": "Small,Medium"}], "path": "/shopify/collections/{handle}/products", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["sortLTH", "sortHTL", "newest"], "in": "query", "name": "sortBy", "type": "string"}, {"enum": ["manual", "best-selling", "title-ascending", "title-descending", "price-ascending", "price-descending", "created-ascending", "created-descending"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "product_type", "type": "string"}, {"in": "query", "name": "in_stock_only", "type": "boolean"}, {"in": "query", "name": "option_size", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopify-collections": {"bodyParam": null, "bodyRequired": false, "id": "shopify-collections", "method": "GET", "params": [{"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum collections, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/shopify/collections", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopify-page": {"bodyParam": null, "bodyRequired": false, "id": "shopify-page", "method": "GET", "params": [{"description": "Page handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "accessibility"}, {"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}], "path": "/shopify/pages/{handle}", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "shopify-pages": {"bodyParam": null, "bodyRequired": false, "id": "shopify-pages", "method": "GET", "params": [{"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum pages, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/shopify/pages", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopify-product": {"bodyParam": null, "bodyRequired": false, "id": "shopify-product", "method": "GET", "params": [{"description": "Product handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "mens-wool-runners"}, {"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}], "path": "/shopify/products/{handle}", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "shopify-product-recommendations": {"bodyParam": null, "bodyRequired": false, "id": "shopify-product-recommendations", "method": "GET", "params": [{"description": "Product handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "mens-wool-runners"}, {"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}, {"description": "Maximum products, defaults to 10 and supports up to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Recommendation intent. Allowed values: related, complementary", "enum": ["related", "complementary"], "in": "query", "name": "intent", "type": "string", "x-example": "related"}], "path": "/shopify/products/{handle}/recommendations", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["related", "complementary"], "in": "query", "name": "intent", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopify-products": {"bodyParam": null, "bodyRequired": false, "id": "shopify-products", "method": "GET", "params": [{"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum products, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}, {"description": "SSR-fallback transport only (transport_mode ssr_embedded). Allowed values: sortLTH, sortHTL, newest. Omit for the storefront's default relevancy order. Rejected as an invalid param for classic-transport stores.", "enum": ["sortLTH", "sortHTL", "newest"], "in": "query", "name": "sortBy", "type": "string", "x-example": "sortLTH"}, {"description": "Storefront-filtering transport. Allowed values: manual, best-selling, title-ascending, title-descending, price-ascending, price-descending, created-ascending, created-descending. Omit for the collection's own default order.", "enum": ["manual", "best-selling", "title-ascending", "title-descending", "price-ascending", "price-descending", "created-ascending", "created-descending"], "in": "query", "name": "sort_by", "type": "string", "x-example": "price-ascending"}, {"description": "Storefront-filtering transport. Minimum price (inclusive), in the storefront's display currency's major unit.", "in": "query", "name": "min_price", "type": "number", "x-example": 10}, {"description": "Storefront-filtering transport. Maximum price (inclusive), in the storefront's display currency's major unit.", "in": "query", "name": "max_price", "type": "number", "x-example": 100}, {"description": "Storefront-filtering transport, comma-separated. Exact product-type display strings from the storefront's own Product Type facet -- see facets.product_type in an unfiltered response for the live value set.", "in": "query", "name": "product_type", "type": "string", "x-example": "Hats,T-Shirts"}, {"description": "Storefront-filtering transport. true restricts to currently in-stock items only.", "in": "query", "name": "in_stock_only", "type": "boolean", "x-example": true}, {"description": "Storefront-filtering transport. Example dynamic variant-option filter: comma-separated exact display values for the storefront's own size option (e.g. option_size=Small,Medium). Any variant option name is accepted the same way (option_color, ...) -- see facets in an unfiltered response for the live option names/values per store.", "in": "query", "name": "option_size", "type": "string", "x-example": "Small,Medium"}], "path": "/shopify/products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["sortLTH", "sortHTL", "newest"], "in": "query", "name": "sortBy", "type": "string"}, {"enum": ["manual", "best-selling", "title-ascending", "title-descending", "price-ascending", "price-descending", "created-ascending", "created-descending"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "product_type", "type": "string"}, {"in": "query", "name": "in_stock_only", "type": "boolean"}, {"in": "query", "name": "option_size", "type": "string"}], "security": ["ApiKeyAuth"]}, "shopify-search-suggest": {"bodyParam": null, "bodyRequired": false, "id": "shopify-search-suggest", "method": "GET", "params": [{"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}, {"description": "Search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "wool"}, {"description": "Comma-separated suggestion types. Allowed values: product, collection, query", "in": "query", "name": "types", "type": "string", "x-example": "product,collection,query"}, {"description": "Maximum results per type, defaults to 10 and supports up to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/shopify/search/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "types", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopify-sitemap-urls": {"bodyParam": null, "bodyRequired": false, "id": "shopify-sitemap-urls", "method": "GET", "params": [{"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}, {"description": "Sitemap type. Allowed values: all, products, collections, pages, blogs, agentic_discovery, other", "enum": ["all", "products", "collections", "pages", "blogs", "agentic_discovery", "other"], "in": "query", "name": "type", "type": "string", "x-example": "products"}, {"description": "Maximum URL entries, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/shopify/sitemap/urls", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"enum": ["all", "products", "collections", "pages", "blogs", "agentic_discovery", "other"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shopify-sitemaps": {"bodyParam": null, "bodyRequired": false, "id": "shopify-sitemaps", "method": "GET", "params": [{"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}], "path": "/shopify/sitemaps", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "shopify-store": {"bodyParam": null, "bodyRequired": false, "id": "shopify-store", "method": "GET", "params": [{"description": "Shopify storefront URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.allbirds.com"}], "path": "/shopify/store", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["shopify-collection-products", "shopify-collections", "shopify-page", "shopify-pages", "shopify-product", "shopify-product-recommendations", "shopify-products", "shopify-search-suggest", "shopify-sitemap-urls", "shopify-sitemaps", "shopify-store"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-shopify-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('collections') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopify-collections', params, response_type: response_type)
      end
      define_method('collection_products') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopify-collection-products', params, response_type: response_type)
      end
      define_method('pages') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopify-pages', params, response_type: response_type)
      end
      define_method('page') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopify-page', params, response_type: response_type)
      end
      define_method('products') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopify-products', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopify-product', params, response_type: response_type)
      end
      define_method('product_recommendations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopify-product-recommendations', params, response_type: response_type)
      end
      define_method('search_suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopify-search-suggest', params, response_type: response_type)
      end
      define_method('sitemap_urls') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopify-sitemap-urls', params, response_type: response_type)
      end
      define_method('sitemaps') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopify-sitemaps', params, response_type: response_type)
      end
      define_method('store') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shopify-store', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
