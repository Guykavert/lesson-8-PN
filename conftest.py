import pytest
import requests
from config import Config


@pytest.fixture(scope="session", autouse=True)
def check_api_availability():
    """Проверка доступности API перед запуском тестов"""
    try:
        response = requests.get(
            f"{Config.get_base_url()}/projects",
            headers={"Authorization": f"Bearer {Config.API_TOKEN}"}
        )
        if response.status_code == 401:
            pytest.fail("Invalid API token. Please check Config.API_TOKEN")
    except requests.exceptions.ConnectionError:
        pytest.fail("API is not available. Please check your connection and BASE_URL")
