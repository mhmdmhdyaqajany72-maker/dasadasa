"""Shared pytest fixtures. Use synthetic data only."""
import pytest


@pytest.fixture
def synthetic_actor_id() -> str:
    """Return a synthetic identifier for isolated tests."""
    return "actor-test-0001"
