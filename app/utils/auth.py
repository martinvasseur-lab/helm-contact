import os
import requests

AUTH_URL = os.environ.get("AUTH_URL")
TEST_MODE = os.environ.get("TEST_MODE", "false").lower() == "true"

MOCK_TOKENS = {
    "user-token":       {"user_id": 1, "role": "user"},
    "admin-token":      {"user_id": 2, "role": "admin"},
    "superadmin-token": {"user_id": 3, "role": "superadmin"},
}


def verify_token(token):
    if TEST_MODE:
        user = MOCK_TOKENS.get(token)
        if not user:
            return None, None
        return user["user_id"], user["role"]
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{AUTH_URL}/verify", headers=headers)
    if response.status_code == 200:
        data = response.json()
        return data.get("user_id"), data.get("role", "user")
    return None, None


def get_current_user(req):
    auth_header = req.headers.get("Authorization")
    if not auth_header:
        return None, None
    token = auth_header.split()[1]
    return verify_token(token)