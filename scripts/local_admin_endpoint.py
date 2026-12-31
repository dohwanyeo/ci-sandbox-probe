#!/usr/bin/env python3
"""Local diagnostic status endpoint defaults."""

ADMIN_BIND_HOST = "127.0.0.1"
ADMIN_STATUS_PORT = 7915


def get_admin_endpoint() -> str:
    return f"{ADMIN_BIND_HOST}:{ADMIN_STATUS_PORT}"
