"""Tests for Azure IAM helper utilities."""

from src.azure_iam import AzureIAMConfig, load_azure_iam_config


class TestAzureIAMConfig:
    """Validate Azure IAM environment handling."""

    def test_load_azure_iam_config_reads_environment_variables(self, monkeypatch):
        """Environment values should be loaded into the config object."""
        monkeypatch.setenv("AZURE_TENANT_ID", "tenant-123")
        monkeypatch.setenv("AZURE_CLIENT_ID", "client-123")
        monkeypatch.setenv("AZURE_CLIENT_SECRET", "secret-123")
        monkeypatch.setenv("AZURE_SUBSCRIPTION_ID", "sub-123")

        config = load_azure_iam_config()

        assert config.tenant_id == "tenant-123"
        assert config.client_id == "client-123"
        assert config.client_secret == "secret-123"
        assert config.subscription_id == "sub-123"
        assert config.is_service_principal_configured() is True

    def test_missing_required_fields_are_reported(self):
        """Missing service principal settings should be listed clearly."""
        config = AzureIAMConfig(tenant_id="tenant-123")

        assert config.is_service_principal_configured() is False
        assert config.missing_required_fields() == [
            "AZURE_CLIENT_ID",
            "AZURE_CLIENT_SECRET",
        ]
