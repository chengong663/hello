# -*- coding: utf-8 -*-
"""上传图片 + 创建公众号草稿"""
import json
import os
import re
import sys
import time

import requests

APPID = "wx0ec5b55fb1b43420"
SECRET = "69bfbf2a4f971b83c72a2ee3fbea9810"
BASE = "https://api.weixin.qq.com"
DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(DIR, "assets")

TITLE = "同一份 1 年账单，3 个 AI 算出的支出差了 6000 块"
AUTHOR = "TraeWork"
DIGEST = "2147 笔账单，清洗后 1836 笔。A 把 3 笔还款当消费，B 总额准却三成进了「其他」，C 差 200 块但 11 个品类。附品类表和提示词。"


def j(r):
    try:
        return r.json()
    except Exception:
        print(r.text[:400], file=sys.stderr)
        raise


def post(url, **kw):
    last = None
    for _ in range(2):
        d = j(requests.post(url, timeout=60, **kw))
        last = d
        if d.get("errcode") == 40164:
            print("[warn] 40164 白名单，重试一次", file=sys.stderr)
            time.sleep(2)
            continue
        return d
    return last


def get(url, **kw):
    last = None
    for _ in range(2):
        d = j(requests.get(url, timeout=60, **kw))
        last = d
        if d.get("errcode") == 40164:
            print("[warn] 40164 白名单，重试一次", file=sys.stderr)
            time.sleep(2)
            continue
        return d
    return last


def token():
    d = post(
        BASE + "/cgi-bin/stable_token",
        json={"grant_type": "client_credential", "appid": APPID, "secret": SECRET, "force_refresh": False},
    )
    if d.get("access_token"):
        return d["access_token"]
    d = get(BASE + "/cgi-bin/token", params={"grant_type": "client_credential", "appid": APPID, "secret": SECRET})
    if not d.get("access_token"):
        raise SystemExit("token failed: %s" % d)
    return d["access_token"]


def mat(tk, path):
    with open(path, "rb") as fp:
        d = post(BASE + "/cgi-bin/material/add_material", params={"access_token": tk, "type": "image"}, files={"media": fp})
    if not d.get("media_id"):
        raise SystemExit("material failed %s: %s" % (path, d))
    return d["media_id"]


def inline(tk, path):
    with open(path, "rb") as fp:
        d = post(BASE + "/cgi-bin/media/uploadimg", params={"access_token": tk}, files={"media": fp})
    if not d.get("url"):
        raise SystemExit("uploadimg failed %s: %s" % (path, d))
    return d["url"]


def main():
    tk = token()
    html = open(os.path.join(DIR, "body.html"), encoding="utf-8").read()

    def repl(m):
        p = os.path.join(DIR, m.group(1))
        url = inline(tk, p)
        print("[img]", m.group(1), "->", url)
        return 'src="%s"' % url

    html = re.sub(r'src="(assets/[^"]+)"', repl, html)
    if "assets/" in html or "mmbiz.qpic.cn" not in html:
        raise SystemExit("图片替换失败")
    open(os.path.join(DIR, "body_final.html"), "w", encoding="utf-8").write(html)

    thumb = mat(tk, os.path.join(ASSETS, "cover.png"))
    print("[thumb]", thumb)
    pack = mat(tk, os.path.join(ASSETS, "pack.png"))
    print("[pack]", pack)

    article = {
        "title": TITLE,
        "author": AUTHOR,
        "digest": DIGEST,
        "content": html,
        "content_source_url": "",
        "thumb_media_id": thumb,
        "need_open_comment": 1,
        "only_fans_can_comment": 0,
    }
    d = post(BASE + "/cgi-bin/draft/add", params={"access_token": tk}, data=json.dumps({"articles": [article]}, ensure_ascii=False).encode("utf-8"))
    print("[draft]", d)
    if not d.get("media_id"):
        raise SystemExit("draft failed")
    json.dump({"title": TITLE, "media_id": d["media_id"], "thumb": thumb, "pack": pack}, open(os.path.join(DIR, "draft_result.json"), "w"), ensure_ascii=False, indent=2)
    print("MEDIA_ID", d["media_id"])


if __name__ == "__main__":
    main()
