# ASOS Scraper API

Scrape ASOS with a JSON API. This repo has working Python examples for DataGuru's ASOS scraper APIs: ASOS Product Details and ASOS Product Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0018 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## ASOS APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [ASOS Product Details](#asos-product-details) | Get product details from an ASOS product URL, including price and discount, stock per size, colour, description, fit and care information, materials, ratings and recent reviews, and images. | $0.0018 | [https://dataguru.cc/apis/asos-product-details/](https://dataguru.cc/apis/asos-product-details/) |
| [ASOS Product Search](#asos-product-search) | Search ASOS by keyword and get matching fashion products with titles, brands, prices and discounts, colours, images and selling-fast flags. | $0.0018 | [https://dataguru.cc/apis/asos-product-search/](https://dataguru.cc/apis/asos-product-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/asos-scraper-api.git
cd asos-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py asos-product-details
```

## Examples

Every example covers all 2 ASOS APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O asos.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### ASOS Product Details

Get product details from an ASOS product URL, including price and discount, stock per size, colour, description, fit and care information, materials, ratings and recent reviews, and images.

- Endpoint: `POST https://api.dataguru.cc/api/v1/asos/products/details`
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/asos-product-details/
- Documentation: https://dataguru.cc/documentation/asos-product-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code of the ASOS store to read prices and stock from (default US). Supported: US, GB, AU, FR, DE, AT, IT, ES, NL, SE, DK, PL, PR. |
| `product_url` | string | yes | Full ASOS product URL (e.g. https://www.asos.com/us/collusion/collusion-wide-leg-chambray-denim-jeans-in-rinse-wash/prd/210425806). |

**Response fields:** `product_id`, `product_code`, `title`, `brand`, `url`, `location`, `store`, `price`, `in_stock`, `is_restocking_soon`, `is_discontinued`, `selling_fast`, `colour`, `total_colours`, `gender`, `product_type`, `fit_type`, `one_size`, `sizes`, `description`, `description_points`, `brand_description`, `size_and_fit`, `care_info`, `materials`, `country_of_manufacture`, `rating`, `recent_reviews`, `breadcrumbs`, `images`, `video`, `save_count`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/asos/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.asos.com/us/collusion/collusion-wide-leg-chambray-denim-jeans-in-rinse-wash/prd/210425806"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "product_id": "210227367",
  "product_code": "154763654",
  "title": "ASOS DESIGN relaxed tapered jeans in vintage light wash blue",
  "brand": "ASOS DESIGN",
  "url": "https://www.asos.com/us/asos-design/asos-design-relaxed-tapered-jeans-in-vintage-light-wash-blue/prd/210227367",
  "location": "US",
  "store": "US",
  "price": {
    "current_price": 27.49,
    "formatted_current_price": "$27.49",
    "original_price": 54.99,
    "formatted_original_price": "$54.99",
    "discount_percent": 50,
    "lowest_price_30_days": 27.49,
    "currency": "USD",
    "on_sale": true,
    "is_outlet_price": false
  },
  "in_stock": true,
  "is_restocking_soon": false,
  "is_discontinued": false,
  "selling_fast": false,
  "colour": "LIGHT WASH BLUE",
  "total_colours": 1,
  "gender": "Men",
  "product_type": "Jeans",
  "fit_type": "Tapered",
  "one_size": false,
  "sizes": [
    {
      "variant_id": "210227380",
      "size": "W28 L30",
      "brand_size": "W28 L30",
      "colour": "LIGHT WASH BLUE",
      "sku": "154763676",
      "in_stock": false,
      "low_in_stock": false,
      "price": 27.49
    },
    {
      "variant_id": "210227394",
      "size": "W28 L32",
      "brand_size": "W28 L32",
      "colour": "LIGHT WASH BLUE",
      "sku": "154763688",
      "in_stock": true,
      "low_in_stock": true,
      "price": 27.49
    },
    {
      "variant_id": "210227376",
      "size": "W30 L30",
      "brand_size": "W30 L30",
      "colour": "LIGHT WASH BLUE",
      "sku": "154763694",
      "in_stock": false,
      "low_in_stock": false,
      "price": 27.49
    }
  ],
  "description": "Jeans by ASOS DESIGN Relaxed, tapered fit Regular rise Belt loops Concealed fly Five pockets",
  "description_points": [
    "Jeans by ASOS DESIGN",
    "Relaxed, tapered fit",
    "Regular rise",
    "Belt loops",
    "Concealed fly"
  ],
  "brand_description": "This is ASOS DESIGN – your go-to for all the latest trends, no matter who you are, where you’re from and what you’re up to. Exclusive to ASOS, our universal brand is here for you, and comes in Plus and Tall. Created by us, styled by you.",
  "size_and_fit": "Model's height: 185.5cm / 6'1\" Model is wearing: W32 L32",
  "care_info": "Machine wash according to instructions on care labels",
  "materials": "Non-stretch denim: light-blue wash Main: 100% Cotton.",
  "country_of_manufacture": "BD",
  "rating": {
    "average": 3,
    "review_count": 5,
    "percentage_recommended": null,
    "distribution": {
      "1": 2,
      "2": 0,
      "3": 1,
      "4": 0,
      "5": 2
    }
  },
  "recent_reviews": [
    {
      "rating": 1,
      "title": "Ordered for next delivery and still not received",
      "text": "Paid extra for next day delivery last Thursday and still not received item which was purchased for a birthday present and which will now arrive too late.",
      "date": "2026-11-03",
      "verified_purchase": true
    },
    {
      "rating": 3,
      "title": null,
      "text": "Unrealistic image. Definitely not relaxed tapered. More wide fit/baggy. I still wear them but wish the picture was more realistic.",
      "date": "2026-08-28",
      "verified_purchase": false
    },
    {
      "rating": 5,
      "title": null,
      "text": null,
      "date": "2026-12-05",
      "verified_purchase": true
    }
  ],
  "breadcrumbs": [
    "Men",
    "Jeans",
    "ASOS DESIGN relaxed tapered jeans in vintage light wash blue"
  ],
  "images": [
    "https://images.asos-media.com/products/asos-design-relaxed-tapered-jeans-in-vintage-light-wash-blue/210227367-1-lightwashblue",
    "https://images.asos-media.com/products/asos-design-relaxed-tapered-jeans-in-vintage-light-wash-blue/210227367-2",
    "https://images.asos-media.com/products/asos-design-relaxed-tapered-jeans-in-vintage-light-wash-blue/210227367-3",
    "https://images.asos-media.com/products/asos-design-relaxed-tapered-jeans-in-vintage-light-wash-blue/210227367-4",
    "https://images.asos-media.com/products/asos-design-relaxed-tapered-jeans-in-vintage-light-wash-blue/210227367-5"
  ],
  "video": "https://www.asos-video.com/video/upload/f_auto:video/q_auto/t_medium_product_video/c_fill,w_576/210227367-catwalk?_a=DATC+piwZAA0",
  "save_count": 253,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "ASOS Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### ASOS Product Search

Search ASOS by keyword and get matching fashion products with titles, brands, prices and discounts, colours, images and selling-fast flags.

- Endpoint: `POST https://api.dataguru.cc/api/v1/asos/products/search`
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/asos-product-search/
- Documentation: https://dataguru.cc/documentation/asos-product-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (up to 200). Default: `48`. |
| `location` | string | no | Two-letter country code of the ASOS store to search (default US). Supported: US, GB, AU, FR, DE, AT, IT, ES, NL, SE, DK, PL, PR. Prices are in that store's currency. |
| `query` | string | yes | Search keywords, e.g. "wide leg jeans" |

**Response fields:** `query`, `location`, `store`, `total_results`, `returned_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/asos/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "wide leg jeans"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "jeans sale",
  "location": "US",
  "store": "US",
  "total_results": 1457,
  "returned_results": 48,
  "results": [
    {
      "product_id": "210189105",
      "title": "Topshop Cinch low rise relaxed jeans in bone",
      "brand": "Topshop",
      "url": "https://www.asos.com/us/topshop/topshop-cinch-low-rise-relaxed-jeans-in-bone/prd/210189105",
      "price": {
        "current_price": 40.0,
        "formatted_current_price": "$40.00",
        "original_price": 80.0,
        "discount_percent": 50,
        "lowest_price_30_days": 40.0,
        "currency": "USD",
        "on_sale": true,
        "is_outlet_price": false
      },
      "colour": "Bone",
      "colour_way_id": "210189140",
      "has_more_colours": false,
      "product_code": "154645328",
      "image": "https://images.asos-media.com/products/topshop-cinch-low-rise-relaxed-jeans-in-bone/210189105-1-bone",
      "additional_images": [
        "https://images.asos-media.com/products/topshop-cinch-low-rise-relaxed-jeans-in-bone/210189105-2",
        "https://images.asos-media.com/products/topshop-cinch-low-rise-relaxed-jeans-in-bone/210189105-3",
        "https://images.asos-media.com/products/topshop-cinch-low-rise-relaxed-jeans-in-bone/210189105-4",
        "https://images.asos-media.com/products/topshop-cinch-low-rise-relaxed-jeans-in-bone/210189105-5",
        "https://images.asos-media.com/products/topshop-cinch-low-rise-relaxed-jeans-in-bone/210189105-6"
      ],
      "video": "https://www.asos-video.com/video/upload/q_auto/t_legacy_product_video/210189105-catwalk",
      "is_selling_fast": true,
      "is_restocking_soon": false,
      "is_new": false,
      "sponsored": false
    },
    {
      "product_id": "209749086",
      "title": "Topshop Ember low rise relaxed straight leg jeans in indigo rinse",
      "brand": "Topshop",
      "url": "https://www.asos.com/us/topshop/topshop-ember-low-rise-relaxed-straight-leg-jeans-in-indigo-rinse/prd/209749086",
      "price": {
        "current_price": 40.0,
        "formatted_current_price": "$40.00",
        "original_price": 80.0,
        "discount_percent": 50,
        "lowest_price_30_days": 40.0,
        "currency": "USD",
        "on_sale": true,
        "is_outlet_price": false
      },
      "colour": "Dark blue",
      "colour_way_id": "209749087",
      "has_more_colours": false,
      "product_code": "152831268",
      "image": "https://images.asos-media.com/products/topshop-ember-low-rise-relaxed-straight-leg-jeans-in-indigo-rinse/209749086-1-darkblue",
      "additional_images": [
        "https://images.asos-media.com/products/topshop-ember-low-rise-relaxed-straight-leg-jeans-in-indigo-rinse/209749086-2",
        "https://images.asos-media.com/products/topshop-ember-low-rise-relaxed-straight-leg-jeans-in-indigo-rinse/209749086-3",
        "https://images.asos-media.com/products/topshop-ember-low-rise-relaxed-straight-leg-jeans-in-indigo-rinse/209749086-4",
        "https://images.asos-media.com/products/topshop-ember-low-rise-relaxed-straight-leg-jeans-in-indigo-rinse/209749086-5",
        "https://images.asos-media.com/products/topshop-ember-low-rise-relaxed-straight-leg-jeans-in-indigo-rinse/209749086-6"
      ],
      "video": null,
      "is_selling_fast": true,
      "is_restocking_soon": false,
      "is_new": false,
      "sponsored": false
    },
    {
      "product_id": "208991397",
      "title": "ASOS DESIGN slim barrel jeans in mid blue",
      "brand": "ASOS DESIGN",
      "url": "https://www.asos.com/us/asos-design/asos-design-slim-barrel-jeans-in-mid-blue/prd/208991397",
      "price": {
        "current_price": 29.99,
        "formatted_current_price": "$29.99",
        "original_price": 59.99,
        "discount_percent": 50,
        "lowest_price_30_days": 29.99,
        "currency": "USD",
        "on_sale": true,
        "is_outlet_price": false
      },
      "colour": "MID BLUE",
      "colour_way_id": "208991404",
      "has_more_colours": false,
      "product_code": "149040859",
      "image": "https://images.asos-media.com/products/asos-design-slim-barrel-jeans-in-mid-blue/208991397-1-midblue",
      "additional_images": [
        "https://images.asos-media.com/products/asos-design-slim-barrel-jeans-in-mid-blue/208991397-2",
        "https://images.asos-media.com/products/asos-design-slim-barrel-jeans-in-mid-blue/208991397-3",
        "https://images.asos-media.com/products/asos-design-slim-barrel-jeans-in-mid-blue/208991397-4",
        "https://images.asos-media.com/products/asos-design-slim-barrel-jeans-in-mid-blue/208991397-5",
        "https://images.asos-media.com/products/asos-design-slim-barrel-jeans-in-mid-blue/208991397-6"
      ],
      "video": "https://www.asos-video.com/video/upload/q_auto/t_legacy_product_video/208991397-catwalk",
      "is_selling_fast": true,
      "is_restocking_soon": false,
      "is_new": false,
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "ASOS Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
