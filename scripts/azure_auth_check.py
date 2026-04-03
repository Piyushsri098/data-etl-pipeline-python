#!/usr/bin/env python
"""Safe local checker for Azure IAM / Microsoft Entra ID configuration."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.azure_iam import get_management_access_token, load_azure_iam_config, summarize_azure_setup


def main() -> int:
    """Run a safe Azure IAM readiness check."""
    parser = argparse.ArgumentParser(
        description="Check Azure IAM / Entra ID setup for this repository"
    )
    parser.add_argument(
        "--check-token",
        action="store_true",
        help="Attempt to request an Azure management token using configured credentials",
    )
    args = parser.parse_args()

    config = load_azure_iam_config()
    print(summarize_azure_setup(config))
    print(f"Azure settings summary: {config.masked_summary()}")

    if not args.check_token:
        print("Token request skipped. Re-run with --check-token after configuring credentials.")
        return 0

    try:
        token = get_management_access_token()
        print(f"Access token acquired successfully. Token prefix: {token[:20]}...")
        return 0
    except Exception as exc:  # pragma: no cover - depends on local Azure auth state
        print(f"Azure token check failed: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
