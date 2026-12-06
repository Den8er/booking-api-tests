from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from threading import Barrier

import pytest
from fastapi.testclient import TestClient
from app import create_app

SLOT = {"starts_at": "2030-01-02T10:00:00Z"}


@pytest.fixture
def client(tmp_path):
    now = datetime(2030, 1, 1, tzinfo=timezone.utc)
    with TestClient(create_app(tmp_path / "book.db", lambda: now)) as session:
        yield session


def test_cancel_and_rebook(client):
    result = client.post("/bookings", json=SLOT)
    assert result.status_code == 201
    url = "/bookings/" + result.json()["id"]
    assert client.delete(url).status_code == 204
    assert client.delete(url).status_code == 404
    assert client.post("/bookings", json=SLOT).status_code == 201


@pytest.mark.parametrize("start", ["2029-01-01T10:00:00Z", "2030-01-01T00:00:00Z",
                                   "2030-01-02T10:15:00Z", "2030-01-02T10:00:01Z", "2030-01-02T10:00:00"])
def test_slot_boundaries(client, start):
    assert client.post("/bookings", json={"starts_at": start}).status_code == 422


def test_equivalent_timezone(client):
    assert client.post("/bookings", json=SLOT).status_code == 201
    assert client.post("/bookings", json={"starts_at": "2030-01-02T15:00:00+05:00"}).status_code == 409


def test_two_simultaneous_clients(client):
    gate = Barrier(2)

    def reserve(_):
        gate.wait(timeout=5)
        return client.post("/bookings", json=SLOT).status_code
    with ThreadPoolExecutor(2) as pool:
        assert sorted(pool.map(reserve, range(2))) == [201, 409]
