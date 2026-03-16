# Pytest configuration for maxtest-bridge example

# Enable the maxtest-bridge plugin
pytest_plugins = ["maxtest_bridge.pytest_plugin"]


# You can also add pytest hooks here if needed
def pytest_configure(config):
    """Configure pytest."""
    pass
