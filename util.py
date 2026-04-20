"""Utility helpers — base repo version."""
import os

def get_repo_root():
    return os.path.dirname(os.path.abspath(__file__))
