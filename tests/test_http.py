from contextlib import contextmanager
import http.client
import json
import re
import threading

import pytest

from incident_rehearsal.engine import RehearsalError
from incident_rehearsal.server import create_server


@contextmanager
def running(**kwargs):
    with create_server("kafka-lag", **kwargs) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield server
        finally:
            server.shutdown()
            thread.join(timeout=5)


def request(server, method, path, body=None, headers=None):
    connection = http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=5)
    connection.request(method, path, body=body, headers=headers or {})
    response = connection.getresponse()
    content = response.read()
    result = (response.status, dict(response.getheaders()), content)
    connection.close()
    return result


def authorized(server):
    status, headers, html = request(server, "GET", "/")
    assert status == 200
    token = re.search(rb'const token\s*=\s*"([^"]+)"', html).group(1).decode()
    return {"Content-Type": "application/json", "Origin": f"http://127.0.0.1:{server.server_port}",
            "X-Rehearsal-Token": token}


def post(server, path, data, headers):
    status, _, body = request(server, "POST", path, json.dumps(data), headers)
    return status, json.loads(body)


def test_ui_and_api_hide_unreleased_evidence_and_have_security_headers():
    with running() as server:
        status, headers, body = request(server, "GET", "/")
        assert status == 200
        assert "frame-ancestors 'none'" in headers["Content-Security-Policy"]
        assert headers["Cache-Control"] == "no-store"
        assert "rollback-verified" not in body.decode()
        status, _, body = request(server, "GET", "/api/state")
        assert status == 200 and b"rollback-verified" not in body
        headers = authorized(server)
        status, data = post(server, "/api/decide", {"action_id": "declare-recovery",
                         "evidence_ids": ["rollback-verified"], "rationale": "I guessed a future ID."}, headers)
        assert status == 400 and "unreleased" in data["error"]


def test_mutations_require_both_same_origin_and_token():
    with running() as server:
        good = authorized(server)
        for headers in ({}, {**good, "Origin": "https://evil.example"},
                        {**good, "X-Rehearsal-Token": "wrong"}):
            assert post(server, "/api/advance", {"minutes": 1}, headers)[0] == 403
        assert post(server, "/api/advance", {"minutes": 1}, good)[0] == 200


def test_late_rollback_cannot_expose_or_cite_recovery_before_its_delay():
    with running() as server:
        headers = authorized(server)
        assert post(server, "/api/advance", {"minutes": 18}, headers)[0] == 200
        status, decision = post(server, "/api/decide", {
            "action_id": "rollback-api", "evidence_ids": ["db-latency", "rollback-ready"],
            "rationale": "Restore the compatible version and verify recovery after the delay.",
            "approval": "service_owner",
        }, headers)
        assert status == 200 and decision["executed"]
        status, state = post(server, "/api/advance", {"minutes": 2}, headers)
        assert status == 200
        assert "rollback-metrics" in {e["id"] for e in state["evidence"]}
        assert "rollback-verified" not in json.dumps(state)
        status, error = post(server, "/api/decide", {
            "action_id": "declare-recovery", "evidence_ids": ["rollback-verified"],
            "rationale": "A recovery declaration must wait for verification.",
        }, headers)
        assert status == 400 and "unreleased" in error["error"]
        status, report = post(server, "/api/finish", {}, headers)
        assert status == 200 and report["pending_effects"] == 1
        assert report["decisions"] == [decision]
        status, _, body = request(server, "GET", "/api/export")
        assert status == 200 and json.loads(body) == report
        assert b"rollback-verified" not in body


def test_request_and_lifecycle_boundaries():
    with running() as server:
        headers = authorized(server)
        for path in ("/../engine.py", "/%2e%2e/engine.py", "/api/state?all=true", "/scenarios/kafka-lag.json"):
            assert request(server, "GET", path)[0] == 404
        assert request(server, "GET", "/api/state", headers={"Host": "evil.example"})[0] == 421
        assert request(server, "GET", "/api/export")[0] == 409
        assert request(server, "POST", "/api/advance", "{}", {**headers, "Content-Type": "text/plain"})[0] == 415
        assert request(server, "POST", "/api/advance", "x" * 16_385, headers)[0] == 413
        assert request(server, "POST", "/api/advance", "{", headers)[0] == 400
        assert post(server, "/api/advance", {"minutes": True}, headers)[0] == 400
        assert post(server, "/api/decide", {"action_id": "unknown"}, headers)[0] == 400
        assert post(server, "/api/finish", {}, headers)[0] == 200
        assert post(server, "/api/advance", {"minutes": 1}, headers)[0] == 400
        assert post(server, "/api/finish", {}, headers)[0] == 400
        assert post(server, "/api/decide", {"action_id": "declare-recovery", "evidence_ids": [],
                    "rationale": "A post-finish edit."}, headers)[0] == 400
        assert request(server, "GET", "/api/export")[0] == 200


def test_only_literal_loopback_can_bind():
    for host in ("0.0.0.0", "localhost", "::", "192.168.1.1"):
        with pytest.raises(RehearsalError, match="loopback"):
            create_server("kafka-lag", host)


def test_readable_exports_are_locked_until_finish_and_catalog_hides_keys():
    with running() as server:
        headers = authorized(server)
        for format in ("json", "csv", "html", "md"):
            assert request(server, "GET", "/api/export." + format)[0] == 409
        status, _, body = request(server, "GET", "/api/catalog")
        catalog = json.loads(body)
        assert status == 200 and len(catalog) >= 15
        assert all(set(s) == {"id", "title", "difficulty", "categories", "estimated_minutes", "learning_objective"} for s in catalog)
        assert post(server, "/api/finish", {}, headers)[0] == 200
        for format, content_type in (("json", "application/json"), ("csv", "text/csv"),
                                     ("html", "text/html"), ("md", "text/markdown")):
            status, response_headers, body = request(server, "GET", "/api/export." + format)
            assert status == 200 and response_headers["Content-Type"].startswith(content_type)
            assert b"rollback-verified" not in body


def test_opt_in_session_file_resumes_and_preserves_finished_lock(tmp_path):
    path = tmp_path / "session.json"
    with running(session_path=path) as server:
        assert post(server, "/api/advance", {"minutes": 5}, authorized(server))[0] == 200
    assert path.exists()
    with running(session_path=path) as server:
        status, _, body = request(server, "GET", "/api/state")
        assert status == 200 and json.loads(body)["minute"] == 5
        assert post(server, "/api/finish", {}, authorized(server))[0] == 200
    with running(session_path=path) as server:
        assert json.loads(request(server, "GET", "/api/state")[2])["finished"]
        assert post(server, "/api/advance", {"minutes": 1}, authorized(server))[0] == 400


@pytest.mark.parametrize("length,status", [("²", 411), ("9" * 5000, 413), ("-1", 411)])
def test_extreme_content_length_is_rejected_without_integer_conversion_error(length, status):
    with running() as server:
        headers = {**authorized(server), "Content-Length": length}
        assert request(server, "POST", "/api/advance", "{}", headers)[0] == status
        assert request(server, "GET", "/api/state")[0] == 200


def test_deep_json_is_rejected_and_server_remains_available():
    with running() as server:
        assert request(server, "POST", "/api/advance", "[" * 1200 + "]" * 1200,
                       authorized(server))[0] == 400
        assert request(server, "GET", "/api/state")[0] == 200


def test_duplicate_length_and_transfer_encoding_are_rejected():
    with running() as server:
        headers = authorized(server)
        connection = http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=5)
        connection.putrequest("POST", "/api/advance")
        for key, value in headers.items():
            connection.putheader(key, value)
        connection.putheader("Content-Length", "2")
        connection.putheader("Content-Length", "2")
        connection.endheaders(b"{}")
        response = connection.getresponse()
        assert response.status == 411
        response.read()
        connection.close()
        assert request(server, "POST", "/api/advance", "{}",
                       {**headers, "Transfer-Encoding": "chunked"})[0] == 400
