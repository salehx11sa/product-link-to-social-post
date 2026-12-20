import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])


def field(obj, camel, snake):
    """apify-client 1.x/2.x returns a dict, 3.x returns an object."""
    return obj[camel] if isinstance(obj, dict) else getattr(obj, snake)

run = client.actor("awalbawal/product-link-to-social-post").call(run_input={
    "productUrls": ["https://www.aliexpress.com/item/1005005652871847.html"],
    "language": "en",
    # add your store keys here to get kits for your own links (see README)
})

for kit in client.dataset(field(run, "defaultDatasetId", "default_dataset_id")).iterate_items():
    if kit.get("error"):
        print("error:", kit["error"])
        continue
    print(kit["title"], "·", kit.get("price"), kit.get("currency"), "(demo)" if kit.get("demo") else "")
    print(kit["posts"]["x"])
    print("image:", kit.get("postImageUrl"))
    print()
