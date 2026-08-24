import pytest


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Run Playwright browsers with a visible window instead of headless.",
    )

@pytest.fixture(scope="session")
def headed(request: pytest.FixtureRequest) -> bool:
    """Exposes the --headed CLI flag as a fixture other fixtures can depend on."""
    return request.config.getoption("--headed")