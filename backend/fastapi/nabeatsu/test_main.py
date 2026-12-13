from fastapi.testclient import TestClient

from main import app


client = TestClient(app)

SPECIAL_NUMBERS = {
    3, 6, 9, 12, 13, 15, 18, 21, 23, 24,
    27, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39,
}


def test_get_nabeatsu_returns_40_items_in_order():
    response = client.get("/nabeatsu")

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"

    data = response.json()
    assert len(data) == 40
    assert [item["number"] for item in data] == list(range(1, 41))


def test_get_nabeatsu_returns_expected_message_for_each_number():
    response = client.get("/nabeatsu")
    data = response.json()

    for item in data:
        expected = (
            "オモロ～ワールド～！"
            if item["number"] in SPECIAL_NUMBERS
            else "Hello World!"
        )
        assert item["message"] == expected, f"number={item['number']}"