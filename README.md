# Product Link to Social Post — Amazon, AliExpress, Walmart

Paste a product link, get back everything a deals page needs to publish it:

- **Ready posts** for X (within 280 characters), Instagram ("link in bio"), Telegram, Facebook and Pinterest
- **A designed image**, 1080×1350 (4:5) rendered at 2×, with the product photo, price, old price and discount
- **Your affiliate link**, built by the store's own affiliate API with **your** keys, so the commission is yours
- **A link check** that follows the link hop by hop and confirms your tracking tag survives

English or Arabic (right-to-left design). Price: **3 cents per product**; failed, duplicate or price-less links are free.

This repo shows how to call the hosted [Product Link to Social Post](https://apify.com/awalbawal/product-link-to-social-post) Actor on Apify from **Python, Node.js or `curl`**, e.g. from your own bot, n8n, Make or Zapier.

**Try it with no keys:** a run with no API keys returns two free sample kits (marked `demo: true`) so you see the output before setting anything up.

## Quick start

1. Create a free Apify account and copy your API token from **Settings → API & Integrations**.
2. `export APIFY_TOKEN=your_token`
3. Run one of the examples below.

### curl (free demo, no store keys)

```bash
curl -s -X POST \
  "https://api.apify.com/v2/acts/awalbawal~product-link-to-social-post/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"productUrls":["https://www.aliexpress.com/item/1005005652871847.html"]}'
```

### Python — print the X post and the image link

```bash
pip install apify-client
python examples/run.py
```

### Node.js

```bash
npm install apify-client
node examples/run.mjs
```

## Your own links

Add your store keys to the input and your own links become kits:

| Store | Input fields | Where |
|---|---|---|
| AliExpress | `aliexpressAppKey`, `aliexpressAppSecret`, `aliexpressTrackingId` | portals.aliexpress.com → Open Platform |
| Amazon (all marketplaces) | `amazonCredentialId`, `amazonCredentialSecret`, `amazonPartnerTag` | Associates Central → Tools → Creators API |
| Walmart (US) | `walmartConsumerId`, `walmartPrivateKey`, `walmartPublisherId` | walmart.io affiliate program |

Other options: `language` (`en`/`ar`), `platforms`, `brandName`, `accentColor`, `backgroundColor`, `footerText`, `callToAction`, `extraHashtags`, `renderImage`, `checkLinks`.

## Output (one row per link)

`status`, `store`, `title`, `price`, `wasPrice`, `currency`, `discountPercent`, `affiliateUrl`, `posts.{x,instagram,telegram,facebook,pinterest}`, `postImageUrl`, `linkCheck.{ok,status,hops,finalUrl,tagKept,why}`, `error`.

## License

MIT for the example code in this repo. The Actor itself runs on Apify under its own terms.
