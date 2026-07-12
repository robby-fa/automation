import pytest
from dotenv import dotenv_values
from dataclasses import dataclass


@dataclass
class ValidUser:
    passkey: str
    role: str


# Digiscore config
@pytest.fixture(scope="session")
def config():
    env = dotenv_values(".env")
    return {
        "web_url": env["DIGISCORE_WEB_URL"],
        "api_url": env["DIGISCORE_API_URL"],
        "users":{
            "admin_administrasi":ValidUser(
                passkey=env["DIGISCORE_ADMIN_ADMINISTRASI"] or "",
                role="admin_administrasi"
            ),
            "admin_pertandingan":ValidUser(
                passkey=env["DIGISCORE_ADMIN_PERTANDINGAN"] or "",
                role="admin_pertandingan"
            ),
        }
    }

