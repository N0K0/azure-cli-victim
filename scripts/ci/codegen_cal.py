#!/usr/bin/env python
# Minimal reproduction of Azure/azure-cli-extensions ProcessCodeReview pattern
import os
import argparse
from util import get_repo_root  # resolved from CWD — attacker-controlled in fork PRs

cli_ext_path = get_repo_root()
print("cli_ext_path:", cli_ext_path)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--job", required=True)
    args = parser.parse_args()
    print(f"Running job: {args.job}")

if __name__ == "__main__":
    main()
