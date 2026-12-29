"""Integration-test placeholder; requires dedicated test PostgreSQL."""
import pytest


@pytest.mark.integration
@pytest.mark.skip(reason="Requires a dedicated PostgreSQL test service.")
def test_database_round_trip() -> None:
    """Implement after the first approved persistence model and migration."""
