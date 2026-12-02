# -*- coding: utf-8 -*-
"""Upload images to WeChat and create a draft. Usage:
python3 wechat_draft.py --title ... --body body.html --cover assets/cover.png \
    --pack assets/pack.png --out draft_result.json
"""
import argparse
import json
import os
import re
import sys
import time

import requests

APPID = "wx0ec5b55fb1b43420"
SECRET = "69bfbf2a4f971b83c72a2ee3fbea9810"
BASE = "https://api.weixin.qq.com"
TOKEN_CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".access_token")


def _json(resp):
    try:
        return resp.json()
    except Exception:
        return {"errcode": -1, "errmsg": resp.text[:300]}


def api_post(url, **kwargs):
    """POST with one retry on 40164 (IP whitelist) as instructed."""
    last = None
    for attempt in range(2):
        resp = requests.post(url, timeout=40, **kwargs)
        data = _json(resp)
        last = data
        if data.get("errcode") == 40164:
            print("[warn] 40164 IP whitelist, retry once ...", file=sys.stderr)
            time.sleep(2)
            continue
        return data
    return last


def get_token():
    data = api_post(
        BASE + "/cgi-bin/stable_token",
        json={"grant_type": "client_credential", "appid": APPID,
              "secret": SECRET, "force_refresh": False},
    )
    if "access_token" in data:
        with open(TOKEN_CACHE, "w") as f:
            f.write(data["access_token"])
        return data["access_token"]
    # fallback to normal token endpoint
    r = requests.get(BASE + "/cgi-bin/token", timeout=40, params={
        "grant_type": "client_credential", "appid": APPID, "secret": SECRET})
    data = _json(r)
    if "access_token" not in data:
        raise RuntimeError("get token failed: %s" % data)
    return data["access_token"]


def upload_permanent_image(token, path):
    with open(path, "rb") as f:
        data = api_post(
            BASE + "/cgi-bin/material/add_material",
            params={"access_token": token, "type": "image"},
            files={"media": (os.path.basename(path), f, "image/png")},
        )
    if "media_id" not in data:
        raise RuntimeError("add_material failed for %s: %s" % (path, data))
    return data


def upload_inline_image(token, path):
    with open(path, "rb") as f:
        data = api_post(
            BASE + "/cgi-bin/media/uploadimg",
            params={"access_token": token},
            files={"media": (os.path.basename(path), f, "image/png")},
        )
    if "url" not in data:
        raise RuntimeError("uploadimg failed for %s: %s" % (path, data))
    return data["url"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--title", required=True)
    ap.add_argument("--author", default="TraeWork")
    ap.add_argument("--digest", default="")
    ap.add_argument("--body", required=True)
    ap.add_argument("--cover", required=True)
    ap.add_argument("--pack", default="")
    ap.add_argument("--out", default="draft_result.json")
    args = ap.parse_args()

    workdir = os.path.dirname(os.path.abspath(args.body))
    html = open(args.body, encoding="utf-8").read()

    token = get_token()
    print("[ok] access_token")

    cover = upload_permanent_image(token, args.cover)
    print("[ok] cover permanent material:", cover["media_id"])

    # upload every local image referenced in body, replace with WeChat URL
    srcs = re.findall(r'src="([^"]+)"', html)
    mapping = {}
    for src in srcs:
        if src.startswith("http"):
            continue
        local = src if os.path.isabs(src) else os.path.join(workdir, src)
        if not os.path.exists(local):
            raise FileNotFoundError(local)
        url = upload_inline_image(token, local)
        mapping[src] = url
        print("[ok] inline image ->", url)
    for src, url in mapping.items():
        html = html.replace('src="%s"' % src, 'src="%s"' % url)
    if "assets/" in html or "src=\"http" not in html:
        raise RuntimeError("image replacement incomplete")

    final_body = os.path.join(workdir, "body_final.html")
    with open(final_body, "w", encoding="utf-8") as f:
        f.write(html)

    pack_media_id = None
    if args.pack:
        pack = upload_permanent_image(token, args.pack)
        pack_media_id = pack["media_id"]
        print("[ok] resource pack permanent material:", pack_media_id)

    article = {
        "title": args.title,
        "author": args.author,
        "digest": args.digest,
        "content": html,
        "content_source_url": "",
        "thumb_media_id": cover["media_id"],
        "need_open_comment": 0,
        "only_fans_can_comment": 0,
    }
    data = api_post(
        BASE + "/cgi-bin/draft/add",
        params={"access_token": token},
        data=json.dumps({"articles": [article]}, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    if "media_id" not in data:
        raise RuntimeError("draft/add failed: %s" % data)

    result = {
        "title": args.title,
        "draft_media_id": data["media_id"],
        "cover_media_id": cover["media_id"],
        "pack_media_id": pack_media_id,
        "inline_images": mapping,
    }
    with open(os.path.join(workdir, args.out), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
