"""問題ページの取得。.env の PAIZA_COOKIE を付けて1回だけリクエストする。"""

from __future__ import annotations

import os
import urllib.request
from pathlib import Path

USER_AGENT = "paiza-local (https://github.com/Kackey/paiza-local)"


def load_env(start: Path) -> dict[str, str]:
    """start から親フォルダへ遡って最初に見つかった .env を読む。"""
    for d in [start, *start.parents]:
        env_path = d / ".env"
        if env_path.is_file():
            values = {}
            for line in env_path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                values[key.strip()] = value.strip().strip('"').strip("'")
            return values
    return {}


def get_cookie(start: Path) -> str:
    return os.environ.get("PAIZA_COOKIE") or load_env(start).get("PAIZA_COOKIE", "")


def fetch_html(url: str, cookie: str, timeout: float = 10.0) -> str:
    headers = {"User-Agent": USER_AGENT}
    if cookie:
        headers["Cookie"] = cookie
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as res:
        charset = res.headers.get_content_charset() or "utf-8"
        return res.read().decode(charset, errors="replace")
