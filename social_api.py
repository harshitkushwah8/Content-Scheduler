# social_api.py
import os
import requests
from urllib.parse import urljoin

GRAPH_API_BASE = "https://graph.facebook.com/v17.0"

def _get_env(name):
    v = os.getenv(name)
    if not v:
        raise RuntimeError(f"Environment variable {name} is not set")
    return v

def create_instagram_media_container(ig_user_id: str, access_token: str, media_url: str, caption: str, is_video: bool):
    """
    Create a media container on Instagram Graph API.
    Returns creation_id (container id).
    """
    endpoint = f"{GRAPH_API_BASE}/{ig_user_id}/media"
    params = {
        "access_token": access_token,
        "caption": caption or ""
    }
    if is_video:
        params["media_type"] = "VIDEO"
        params["video_url"] = media_url
    else:
        params["image_url"] = media_url

    print(f"[DEBUG] Creating Instagram media container:")
    print(f"  Endpoint: {endpoint}")
    print(f"  Media URL: {media_url}")
    print(f"  Is Video: {is_video}")
    print(f"  Caption: {caption}")

    r = requests.post(endpoint, data=params, timeout=60)
    
    if r.status_code != 200:
        print(f"[ERROR] Instagram API Error {r.status_code}")
        print(f"  Response: {r.text}")
        r.raise_for_status()
    
    data = r.json()
    cid = data.get("id")
    if not cid:
        raise RuntimeError("No container id returned: " + r.text)
    return cid

def publish_instagram_container(ig_user_id: str, access_token: str, creation_id: str):
    """
    Publish a container. Returns API response dict.
    """
    endpoint = f"{GRAPH_API_BASE}/{ig_user_id}/media_publish"
    params = {"creation_id": creation_id, "access_token": access_token}
    
    print(f"[DEBUG] Publishing Instagram container:")
    print(f"  Endpoint: {endpoint}")
    print(f"  Creation ID: {creation_id}")
    
    r = requests.post(endpoint, data=params, timeout=60)
    
    if r.status_code != 200:
        print(f"[ERROR] Instagram Publish API Error {r.status_code}")
        print(f"  Response: {r.text}")
        r.raise_for_status()
    
    result = r.json()
    print(f"[SUCCESS] Published successfully: {result}")
    return result

def post_to_instagram(post):
    """
    post: SQLAlchemy Post object with attributes:
      - media_filename
      - media_type ('image' or 'video')
      - content (caption)
    This function expects these env variables:
      - INSTAGRAM_IG_USER_ID
      - INSTAGRAM_PAGE_ACCESS_TOKEN
      - APP_BASE_URL (publicly reachable base URL, e.g. https://abcd.ngrok.io)
    
    Falls back to returning success if credentials not configured.
    """
    try:
        ig_user_id = _get_env("INSTAGRAM_IG_USER_ID")
        access_token = _get_env("INSTAGRAM_PAGE_ACCESS_TOKEN")
        base = _get_env("APP_BASE_URL").rstrip("/")
    except RuntimeError as e:
        # If credentials not set, return mock success
        print(f"Instagram credentials not configured: {e}. Returning mock success.")
        return {"status": "mock_success", "message": "Instagram mock posting (credentials not configured)"}

    if not post.media_filename:
        raise RuntimeError("Post has no media_filename; Instagram Graph API requires a media URL")

    media_url = f"{base}/static/uploads/{post.media_filename}"

    is_video = (post.media_type == "video")

    # create container
    creation_id = create_instagram_media_container(
        ig_user_id=ig_user_id,
        access_token=access_token,
        media_url=media_url,
        caption=post.content or "",
        is_video=is_video
    )

    # publish
    publish_result = publish_instagram_container(
        ig_user_id=ig_user_id,
        access_token=access_token,
        creation_id=creation_id
    )
    return publish_result


def post_to_facebook(post):
    """
    Post to Facebook Page
    post: SQLAlchemy Post object with attributes:
      - media_filename
      - media_type ('image' or 'video')
      - content (caption/message)
    
    Requires environment variables:
      - FACEBOOK_PAGE_ID
      - FACEBOOK_ACCESS_TOKEN
      - APP_BASE_URL
    """
    page_id = _get_env("FACEBOOK_PAGE_ID")
    access_token = _get_env("FACEBOOK_ACCESS_TOKEN")
    base = _get_env("APP_BASE_URL").rstrip("/")
    
    endpoint = f"{GRAPH_API_BASE}/{page_id}/feed"
    
    params = {
        "access_token": access_token,
        "message": post.content or ""
    }
    
    # If there's media, add it
    if post.media_filename:
        media_url = f"{base}/static/uploads/{post.media_filename}"
        if post.media_type == "video":
            params["source"] = media_url
        else:
            params["url"] = media_url
    
    r = requests.post(endpoint, data=params, timeout=60)
    r.raise_for_status()
    return r.json()
