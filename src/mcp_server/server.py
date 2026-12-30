"""Code Guard: an MCP server with basic security checks for a project folder."""

from pathlib import Path

from mcp.server import MCPServer

from mcp_server.dependency_check import check_dependency_files
from mcp_server.gitignore_check import check_gitignore_file
from mcp_server.scanner import scan_file, scan_folder

mcp = MCPServer("code-guard")


@mcp.tool()
def scan_secrets(file_path: str) -> list[str]:
    """Find possible hardcoded secrets in a file inside this project."""
    return scan_file(Path.cwd(), file_path)


@mcp.tool()
def scan_project() -> list[str]:
    """Find possible hardcoded secrets in all supported files of this project."""
    return scan_folder(Path.cwd())


@mcp.tool()
def check_gitignore() -> list[str]:
    """Check that sensitive files are listed in this project's .gitignore."""
    return check_gitignore_file(Path.cwd())


@mcp.tool()
def check_dependencies() -> list[str]:
    """Report dependencies that are not pinned to an exact version."""
    return check_dependency_files(Path.cwd())


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()