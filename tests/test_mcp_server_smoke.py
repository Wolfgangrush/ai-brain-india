"""Smoke test: MCP server module imports and the 2 new tools are reachable."""


def test_court_lookup_importable():
    from aibrain_india.mcp_tools.court_lookup import india_court_lookup

    assert callable(india_court_lookup)


def test_citation_validator_importable():
    from aibrain_india.mcp_tools.citation_validator import india_citation_validator

    assert callable(india_citation_validator)


def test_mcp_server_module_importable():
    """mcp_server.py should at minimum be importable without crashing."""
    import aibrain_india.mcp_server  # noqa: F401


def test_mcp_initialize_and_notifications():
    from aibrain_india.mcp_server import handle_request

    init_resp = handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    assert init_resp["jsonrpc"] == "2.0"
    assert init_resp["id"] == 1
    assert init_resp["result"]["serverInfo"]["name"] == "brain"
    assert "tools" in init_resp["result"]["capabilities"]

    notif_resp = handle_request({"jsonrpc": "2.0", "method": "notifications/initialized"})
    assert notif_resp is None


def test_mcp_tools_list():
    from aibrain_india.mcp_server import handle_request

    resp = handle_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
    assert resp["id"] == 2
    tools = {t["name"]: t for t in resp["result"]["tools"]}
    for name in ("brain_status", "india_court_lookup", "india_citation_validator"):
        assert name in tools
        assert "description" in tools[name]
        assert "inputSchema" in tools[name]


def test_mcp_tools_call_and_errors():
    import json
    from aibrain_india.mcp_server import handle_request

    cite_resp = handle_request(
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "india_citation_validator",
                "arguments": {"citation_string": "AIR 1973 SC 1461"},
            },
        }
    )
    assert cite_resp["id"] == 3
    payload = json.loads(cite_resp["result"]["content"][0]["text"])
    assert payload["valid"] is True
    assert payload["format"] == "AIR"

    court_resp = handle_request(
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "india_court_lookup",
                "arguments": {"court_name": "Supreme Court of India"},
            },
        }
    )
    court_payload = json.loads(court_resp["result"]["content"][0]["text"])
    assert court_payload["found"] is True

    bad_tool = handle_request(
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {"name": "nonexistent_tool", "arguments": {}},
        }
    )
    assert bad_tool["error"]["code"] == -32601

    bad_method = handle_request({"jsonrpc": "2.0", "id": 6, "method": "unknown/method"})
    assert bad_method["error"]["code"] == -32601
