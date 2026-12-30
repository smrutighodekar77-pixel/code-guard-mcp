import pytest
from mcp import Client

from mcp_server.server import mcp


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


@pytest.mark.anyio
async def test_lists_security_tools() -> None:
    async with Client(mcp) as client:
        tools = (await client.list_tools()).tools
    names = {tool.name for tool in tools}
    assert names == {"scan_secrets", "scan_project", "check_gitignore", "check_dependencies"}


@pytest.mark.anyio
async def test_scan_secrets_through_mcp(tmp_path, monkeypatch) -> None:
    (tmp_path / "config.py").write_text('API_KEY = "fake-key-123456"\n')
    monkeypatch.chdir(tmp_path)
    async with Client(mcp) as client:
        result = await client.call_tool("scan_secrets", {"file_path": "config.py"})
    assert result.structured_content == {"result": ["Line 1: possible hardcoded secret"]}