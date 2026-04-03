"""Helpers for Azure IAM / Microsoft Entra ID configuration and safe local auth checks."""

from __future__ import annotations

import importlib
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv

AZURE_MANAGEMENT_SCOPE = "https://management.azure.com/.default"


@dataclass(slots=True)
class AzureIAMConfig:
    """Store Azure IAM settings loaded from environment variables."""

    tenant_id: Optional[str] = None
    client_id: Optional[str] = None
    client_secret: Optional[str] = None
    subscription_id: Optional[str] = None

    def missing_required_fields(self) -> list[str]:
        """Return missing environment variables for service principal auth."""
        missing: list[str] = []

        if not self.tenant_id:
            missing.append("AZURE_TENANT_ID")
        if not self.client_id:
            missing.append("AZURE_CLIENT_ID")
        if not self.client_secret:
            missing.append("AZURE_CLIENT_SECRET")

        return missing

    def is_service_principal_configured(self) -> bool:
        """Check whether service principal authentication is fully configured."""
        return not self.missing_required_fields()

    def masked_summary(self) -> dict[str, str]:
        """Return a redacted view of the current Azure IAM settings."""
        return {
            "AZURE_TENANT_ID": _mask_value(self.tenant_id),
            "AZURE_CLIENT_ID": _mask_value(self.client_id),
            "AZURE_CLIENT_SECRET": _mask_value(self.client_secret),
            "AZURE_SUBSCRIPTION_ID": _mask_value(self.subscription_id),
        }


def _mask_value(value: Optional[str]) -> str:
    """Mask secrets and identifiers for safe console output."""
    if not value:
        return "not-set"
    if len(value) <= 6:
        return "***"
    return f"{value[:3]}***{value[-3:]}"


def load_azure_iam_config(env_path: str | Path | None = None) -> AzureIAMConfig:
    """Load Azure IAM settings from a `.env` file and environment variables."""
    dotenv_path = Path(env_path) if env_path else Path(".env")
    load_dotenv(dotenv_path=dotenv_path, override=False)

    return AzureIAMConfig(
        tenant_id=os.getenv("AZURE_TENANT_ID"),
        client_id=os.getenv("AZURE_CLIENT_ID"),
        client_secret=os.getenv("AZURE_CLIENT_SECRET"),
        subscription_id=os.getenv("AZURE_SUBSCRIPTION_ID"),
    )


def summarize_azure_setup(config: Optional[AzureIAMConfig] = None) -> str:
    """Return a human-readable readiness summary for local Azure IAM setup."""
    config = config or load_azure_iam_config()

    if config.is_service_principal_configured():
        return (
            "Azure IAM environment looks ready for service principal authentication. "
            "You can run the optional token check when you are signed in or have valid credentials configured."
        )

    missing = ", ".join(config.missing_required_fields())
    return (
        "Azure IAM starter is configured, but service principal settings are incomplete. "
        f"Missing: {missing}. Copy `.env.example` to `.env` and fill in safe local values before running token-based checks."
    )


def create_default_credential():
    """Create an Azure credential using the local environment or Azure CLI sign-in."""
    try:
        azure_identity = importlib.import_module("azure.identity")
    except ImportError as exc:
        raise ImportError(
            "azure-identity is required for Azure authentication. Install dependencies from requirements.txt first."
        ) from exc

    return azure_identity.DefaultAzureCredential(exclude_interactive_browser_credential=True)


def get_management_access_token(scope: str = AZURE_MANAGEMENT_SCOPE) -> str:
    """Request an Azure management access token using the configured credential chain."""
    credential = create_default_credential()
    token = credential.get_token(scope)
    return token.token
