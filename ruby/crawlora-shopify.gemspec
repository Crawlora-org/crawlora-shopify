require_relative "lib/crawlora/shopify/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-shopify"
  spec.version = Crawlora::Shopify::VERSION
  spec.summary = "Shopify API client for Crawlora (11 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Shopify API. Access store metadata, products, collections, pages, and sitemaps. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shopify-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-shopify", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-shopify/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
