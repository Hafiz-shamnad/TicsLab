import os
import tempfile

import pytest

folder = tempfile.mkdtemp()
os.environ["DATABASE_URL"] = "sqlite:///" + os.path.join(folder, "test.db").replace("\\", "/")
os.environ["STORAGE_DIR"] = os.path.join(folder, "storage")

from fastapi.testclient import TestClient  # noqa: E402

from rate_limit import limiter  # noqa: E402
from main import app  # noqa: E402

client = TestClient(app)


@pytest.fixture(autouse=True)
def fresh_limits():
    limiter.reset()


def user(name):
    email = f"{name}@example.com"
    client.post("/auth/register", json={"email": email, "password": "a-test-password", "full_name": name})
    token = client.post("/auth/login", json={"email": email, "password": "a-test-password"}).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def repo(headers, name):
    return client.post("/api/repos/create-repo", json={"name": name}, headers=headers).json()["id"]


def upload(headers, repo_id, text, name="notes.txt"):
    return client.post(f"/api/repos/{repo_id}/files/upload", files={"upload": (name, text)}, headers=headers)


def test_versions_are_kept():
    alice = user("alice")
    repo_id = repo(alice, "versions")
    assert upload(alice, repo_id, b"one").json()["version"] == 1
    assert upload(alice, repo_id, b"two").json()["version"] == 2
    url = f"/api/repos/{repo_id}/files/notes.txt/version/"
    assert client.get(url + "1", headers=alice).content == b"one"
    assert client.get(url + "2", headers=alice).content == b"two"


def test_each_file_has_its_own_versions():
    alice = user("alice")
    repo_id = repo(alice, "two-files")
    upload(alice, repo_id, b"one")
    upload(alice, repo_id, b"two")
    assert upload(alice, repo_id, b"one", "other.txt").json()["version"] == 1


def test_large_files_are_refused():
    alice = user("alice")
    assert upload(alice, repo(alice, "large"), b"x" * (10 * 1024 * 1024 + 1)).status_code == 413


def test_identical_upload_is_a_conflict():
    alice = user("alice")
    repo_id = repo(alice, "same")
    upload(alice, repo_id, b"one")
    assert upload(alice, repo_id, b"one").status_code == 409


def test_roles():
    alice, bob = user("alice"), user("bob")
    repo_id = repo(alice, "roles")
    upload(alice, repo_id, b"one")
    files = f"/api/repos/{repo_id}/files"
    assert client.get(files, headers=bob).status_code == 403
    client.post(f"/api/repos/{repo_id}/collaborators", json={"user_email": "bob@example.com", "role": "read"}, headers=alice)
    assert client.get(files, headers=bob).status_code == 200
    assert upload(bob, repo_id, b"two").status_code == 403
    assert client.delete(files + "/notes.txt/version/1", headers=bob).status_code == 403
    shared = client.get("/api/repos", headers=bob).json()
    assert {c["user_email"] for c in shared[0]["collaborators"]} == {"alice@example.com", "bob@example.com"}


def test_two_people_can_use_the_same_repo_name():
    assert repo(user("alice"), "website")
    assert repo(user("bob"), "website")


def test_upload_name_stays_in_the_repo_folder():
    alice = user("alice")
    assert upload(alice, repo(alice, "paths"), b"x", "../../escape.txt").json()["filename"] == "escape.txt"


def test_login_is_needed_and_limited():
    assert client.get("/api/repos").status_code == 401
    codes = [client.post("/auth/login", json={"email": "a@example.com", "password": "wrong"}).status_code for _ in range(6)]
    assert codes == [400] * 5 + [429]
