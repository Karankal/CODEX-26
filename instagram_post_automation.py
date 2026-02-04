#!/usr/bin/env python3
import argparse
import json
import os
import sys
from typing import Dict, Optional
from urllib import parse, request


GRAPH_API_BASE = "https://graph.facebook.com/v19.0"


def build_payload(
    image_url: str,
    caption: str,
    access_token: str,
) -> Dict[str, str]:
    return {
        "image_url": image_url,
        "caption": caption,
        "access_token": access_token,
    }


def post_form(url: str, payload: Dict[str, str]) -> Dict[str, object]:
    data = parse.urlencode(payload).encode("utf-8")
    req = request.Request(url, data=data, method="POST")
    with request.urlopen(req) as response:
        body = response.read().decode("utf-8")
    return json.loads(body)


def create_media_container(
    instagram_user_id: str,
    image_url: str,
    caption: str,
    access_token: str,
) -> str:
    payload = build_payload(image_url=image_url, caption=caption, access_token=access_token)
    url = f"{GRAPH_API_BASE}/{instagram_user_id}/media"
    response = post_form(url, payload)
    container_id = response.get("id")
    if not container_id:
        raise RuntimeError(f"Failed to create media container: {response}")
    return str(container_id)


def publish_media_container(
    instagram_user_id: str,
    creation_id: str,
    access_token: str,
) -> str:
    payload = {"creation_id": creation_id, "access_token": access_token}
    url = f"{GRAPH_API_BASE}/{instagram_user_id}/media_publish"
    response = post_form(url, payload)
    media_id = response.get("id")
    if not media_id:
        raise RuntimeError(f"Failed to publish media container: {response}")
    return str(media_id)


def get_env(name: str) -> Optional[str]:
    value = os.environ.get(name)
    return value.strip() if value else None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Automate Instagram posting via the Meta Graph API."
    )
    parser.add_argument("--image-url", help="Public image URL to post.")
    parser.add_argument("--caption", help="Caption text for the Instagram post.")
    parser.add_argument("--access-token", help="Meta Graph API access token.")
    parser.add_argument("--user-id", help="Instagram user ID for the business account.")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the request payload without posting.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    image_url = args.image_url or get_env("INSTAGRAM_IMAGE_URL")
    caption = args.caption or get_env("INSTAGRAM_CAPTION")
    access_token = args.access_token or get_env("INSTAGRAM_ACCESS_TOKEN")
    user_id = args.user_id or get_env("INSTAGRAM_USER_ID")

    missing = [
        name
        for name, value in [
            ("image URL", image_url),
            ("caption", caption),
            ("access token", access_token),
            ("user ID", user_id),
        ]
        if not value
    ]
    if missing:
        print(f"Missing required values: {', '.join(missing)}", file=sys.stderr)
        return 1

    if args.dry_run:
        payload = build_payload(
            image_url=image_url,
            caption=caption,
            access_token=access_token,
        )
        print(json.dumps(payload, indent=2))
        return 0

    try:
        container_id = create_media_container(
            instagram_user_id=user_id,
            image_url=image_url,
            caption=caption,
            access_token=access_token,
        )
        media_id = publish_media_container(
            instagram_user_id=user_id,
            creation_id=container_id,
            access_token=access_token,
        )
    except Exception as exc:
        print(f"Error posting to Instagram: {exc}", file=sys.stderr)
        return 1

    print(f"Posted Instagram media ID: {media_id}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
