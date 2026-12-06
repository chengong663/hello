# -*- coding: utf-8 -*-
import argparse, json, os, re, sys, time
import requests

APPID = "wx0ec5b55fb1b43420"
SECRET = "69bfbf2a4f971b83c72a2ee3fbea9810"
BASE = "https://api.weixin.qq.com"


def j(resp):
    try:
        return resp.json()
    except Exception:
        return {"errcode": -1, "errmsg": resp.text[:300]}


def post(url, **kw):
    last = None
    for _ in range(2):
        data = j(requests.post(url, timeout=40, **kw))
        last = data
        if data.get("errcode") == 40164:
            print("[warn] 40164, retry once ...", file=sys.stderr)
            time.sleep(2)
            continue
        return data
    return last


def token():
    d = post(BASE + "/cgi-bin/stable_token", json={
        "grant_type": "client_credential", "appid": APPID,
        "secret": SECRET, "force_refresh": False})
    if "access_token" in d:
        return d["access_token"]
    d = j(requests.get(BASE + "/cgi-bin/token", timeout=40, params={
        "grant_type": "client_credential", "appid": APPID, "secret": SECRET}))
    if "access_token" not in d:
        raise RuntimeError(d)
    return d["access_token"]


def upload_material(tk, path):
    with open(path, "rb") as f:
        d = post(BASE + "/cgi-bin/material/add_material",
                 params={"access_token": tk, "type": "image"},
                 files={"media": (os.path.basename(path), f, "image/png")})
    if "media_id" not in d:
        raise RuntimeError(d)
    return d


def upload_inline(tk, path):
    with open(path, "rb") as f:
        d = post(BASE + "/cgi-bin/media/uploadimg",
                 params={"access_token": tk},
                 files={"media": (os.path.basename(path), f, "image/png")})
    if "url" not in d:
        raise RuntimeError(d)
    return d["url"]


ap = argparse.ArgumentParser()
ap.add_argument("--title", required=True)
ap.add_argument("--author", default="TraeWork")
ap.add_argument("--digest", default="")
ap.add_argument("--body", required=True)
ap.add_argument("--cover", required=True)
ap.add_argument("--pack", default="")
ap.add_argument("--out", default="draft_result.json")
a = ap.parse_args()

wd = os.path.dirname(os.path.abspath(a.body))
html = open(a.body, encoding="utf-8").read()
tk = token()
print("[ok] token")

cover = upload_material(tk, a.cover)
print("[ok] cover", cover["media_id"])

mapping = {}
for src in re.findall(r'src="([^"]+)"', html):
    if src.startswith("http"):
        continue
    local = src if os.path.isabs(src) else os.path.join(wd, src)
    mapping[src] = upload_inline(tk, local)
    print("[ok] inline", mapping[src])
for src, url in mapping.items():
    html = html.replace('src="%s"' % src, 'src="%s"' % url)
if "assets/" in html or "mmbiz.qpic.cn" not in html:
    raise RuntimeError("image replacement incomplete")
open(os.path.join(wd, "body_final.html"), "w", encoding="utf-8").write(html)

pack_id = None
if a.pack:
    pack_id = upload_material(tk, a.pack)["media_id"]
    print("[ok] pack", pack_id)

article = {
    "title": a.title, "author": a.author, "digest": a.digest,
    "content": html, "content_source_url": "",
    "thumb_media_id": cover["media_id"],
    "need_open_comment": 0, "only_fans_can_comment": 0,
}
d = post(BASE + "/cgi-bin/draft/add", params={"access_token": tk},
         data=json.dumps({"articles": [article]}, ensure_ascii=False).encode("utf-8"),
         headers={"Content-Type": "application/json; charset=utf-8"})
if "media_id" not in d:
    raise RuntimeError(d)

res = {"title": a.title, "draft_media_id": d["media_id"],
       "cover_media_id": cover["media_id"], "pack_media_id": pack_id,
       "inline_images": mapping}
open(os.path.join(wd, a.out), "w", encoding="utf-8").write(
    json.dumps(res, ensure_ascii=False, indent=2))
print(json.dumps(res, ensure_ascii=False, indent=2))
