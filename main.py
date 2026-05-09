import sys
import re
import json

from curl_cffi import requests

APP_ID = "936619743392459"
ASBD_ID = "359341"
DOC_ID = "25516980651312394"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36"


def shortcode_to_media_id(shortcode):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
    media_id = 0
    for char in shortcode:
        media_id = media_id * 64 + alphabet.index(char)
    return str(media_id)


def extract_shortcode(url):
    match = re.search(r'instagram\.com/(?:p|reel|reels)/([A-Za-z0-9_\-]+)', url)
    if not match:
        raise ValueError(f"Could not extract shortcode from URL: {url}")
    return match.group(1)


def get_page_tokens(shortcode, session):
    url = f"https://www.instagram.com/p/{shortcode}/"
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Sec-Fetch-Site": "none",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Dest": "document",
    }
    resp = session.get(url, headers=headers)
    html = resp.text

    lsd_match = re.search(r'"LSD",\[\],\{"token":"([^"]+)"', html)
    if not lsd_match:
        lsd_match = re.search(r'"token":"([A-Za-z0-9_\-]{20,})"', html)
    lsd = lsd_match.group(1) if lsd_match else ""

    set_cookie = resp.headers.get("set-cookie", "")
    if isinstance(set_cookie, list):
        set_cookie = "; ".join(set_cookie)
    csrf_match = re.search(r'csrftoken=([^;,\s]+)', set_cookie)
    if not csrf_match:
        csrf_match = re.search(r'"csrf_token"\s*:\s*"([^"]+)"', html)
    csrf = csrf_match.group(1) if csrf_match else session.cookies.get("csrftoken", "")

    return lsd, csrf


def fetch_comments_page(media_id, after, lsd, csrf, session):
    variables = {
        "after": after,
        "before": None,
        "first": 12,
        "last": None,
        "media_id": media_id,
        "sort_order": "popular",
        "__relay_internal__pv__PolarisIsLoggedInrelayprovider": False,
    }

    data = {
        "__d": "www",
        "__user": "0",
        "__a": "1",
        "__req": "k",
        "__comet_req": "7",
        "lsd": lsd,
        "fb_api_caller_class": "RelayModern",
        "fb_api_req_friendly_name": "PolarisPostCommentsPaginationQuery",
        "server_timestamps": "true",
        "variables": json.dumps(variables),
        "doc_id": DOC_ID,
    }

    headers = {
        "User-Agent": USER_AGENT,
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept": "*/*",
        "Origin": "https://www.instagram.com",
        "Sec-Fetch-Site": "same-origin",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Dest": "empty",
        "x-csrftoken": csrf,
        "x-ig-app-id": APP_ID,
        "x-asbd-id": ASBD_ID,
        "x-fb-lsd": lsd,
        "x-fb-friendly-name": "PolarisPostCommentsPaginationQuery",
    }

    resp = session.post(
        "https://www.instagram.com/graphql/query",
        data=data,
        headers=headers,
    )
    return resp.json()


def parse_comments(payload):
    comments = []
    try:
        conn = payload["data"]["xdt_api__v1__media__comments__connection"]
    except (KeyError, TypeError):
        try:
            root = payload.get("data", {})
            for key in root:
                if "comment" in key.lower():
                    conn = root[key]
                    break
            else:
                return comments, None
        except Exception:
            return comments, None

    edges = conn.get("edges", [])
    for edge in edges:
        node = edge.get("node", {})
        username = node.get("user", {}).get("username", "")
        text = node.get("text", "")
        if username:
            comments.append((username, text))

    page_info = conn.get("page_info", {})
    end_cursor = page_info.get("end_cursor") if page_info.get("has_next_page") else None
    return comments, end_cursor


def scrape_comments(url):
    shortcode = extract_shortcode(url)
    media_id = shortcode_to_media_id(shortcode)
    slug = shortcode

    session = requests.Session(impersonate="chrome146")

    print(f"Fetching page for shortcode: {shortcode}")
    lsd, csrf = get_page_tokens(shortcode, session)
    print(f"lsd={lsd[:10]}... csrf={csrf[:10]}...")

    all_comments = []
    cursor = None
    page = 1

    while True:
        print(f"Fetching comments page {page}...")
        payload = fetch_comments_page(media_id, cursor, lsd, csrf, session)
        comments, next_cursor = parse_comments(payload)

        if not comments and page == 1:
            print("No comments found. Response keys:", list(payload.get("data", {}).keys()))
            break

        all_comments.extend(comments)
        print(f"  Got {len(comments)} comments (total: {len(all_comments)})")

        if not next_cursor:
            break

        cursor = next_cursor
        page += 1

    output_file = f"comments_{slug}.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        for username, text in all_comments:
            f.write(f"{username}:{text}\n")

    print(f"\nSaved {len(all_comments)} comments to {output_file}")


if __name__ == "__main__":
    url = input("URL: ")
    if not url:
        print("URL NOT FOUND")
        exit(0)
    scrape_comments(url)
