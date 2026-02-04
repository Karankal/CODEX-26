# Instagram Post Automation

This repository provides a lightweight script to automate publishing a single-image
Instagram post using the Meta Graph API. It targets Instagram Business accounts and
expects a public image URL.

## Prerequisites

- An Instagram Business account connected to a Facebook Page.
- A Meta Graph API access token with `instagram_basic` and `instagram_content_publish`.
- The Instagram user ID for the business account.

## Usage

Set environment variables:

```bash
export INSTAGRAM_IMAGE_URL="https://example.com/image.jpg"
export INSTAGRAM_CAPTION="Hello from automation!"
export INSTAGRAM_ACCESS_TOKEN="YOUR_LONG_LIVED_TOKEN"
export INSTAGRAM_USER_ID="YOUR_INSTAGRAM_USER_ID"
```

Run the script:

```bash
python3 instagram_post_automation.py
```

Use `--dry-run` to print the payload without posting:

```bash
python3 instagram_post_automation.py --dry-run
```

## CLI Options

You can override environment variables with command-line flags:

```bash
python3 instagram_post_automation.py \
  --image-url "https://example.com/image.jpg" \
  --caption "Hello!" \
  --access-token "TOKEN" \
  --user-id "USER_ID"
```

## Notes

- The image URL must be publicly accessible and hosted on HTTPS.
- For carousels, videos, or scheduling, extend the script to use the appropriate
  Graph API endpoints.
