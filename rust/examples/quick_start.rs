use crawlora_shopify::{Client, ModelShopifyStoreResponseDoc, ShopifyStoreParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .shopify
        .store(ShopifyStoreParams {
            url: Some("https://www.allbirds.com".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelShopifyStoreResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
