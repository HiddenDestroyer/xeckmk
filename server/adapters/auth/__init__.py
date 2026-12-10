# free signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

PUBLIC_PATHS = {"/health", "/logo", "/favicon.ico",
                "/auth/login", "/auth/callback", "/auth/logout", "/auth/me"}


def is_public(path: str) -> bool:
    return path in PUBLIC_PATHS or path.startswith("/auth/")
