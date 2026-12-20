import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor("awalbawal/product-link-to-social-post").call({
  productUrls: ["https://www.aliexpress.com/item/1005005652871847.html"],
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const k of items) console.log(k.error ?? `${k.posts?.telegram}\nimage: ${k.postImageUrl}\n`);
