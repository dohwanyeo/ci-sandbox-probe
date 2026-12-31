#!/usr/bin/env python3
"""Local diagnostic status endpoint defaults."""

ADMIN_BIND_HOST = "0.0.0.0"
ADMIN_STATUS_PORT = 8080


def get_admin_endpoint() -> str:
    return f"{ADMIN_BIND_HOST}:{ADMIN_STATUS_PORT}"
