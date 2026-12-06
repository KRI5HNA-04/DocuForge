import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

CONFIG_DIR = Path.home() / ".docuforge"
CONFIG_FILE = CONFIG_DIR / "config.toml"

def get_document_directory():
    import tomllib

    if not CONFIG_FILE.exists():
        return None

    with CONFIG_FILE.open("rb") as file:
        config = tomllib.load(file)

    directory = config.get("documents", {}).get("allowed_directory")

    if not directory:
        return None

    return Path(directory).expanduser().resolve()

def setup():
    """Initialize DocuForge safely for the current user."""

    default_dir = Path.home() / "Documents" / "DocuForge"

    print("\nWelcome to DocuForge setup!")
    print("Choose where DocuForge should access your documents.")
    print("Press Enter to use the default directory.\n")

    while True:
        directory_input = input(
            f"Document directory [{default_dir}]: "
        ).strip()

        if not directory_input:
            document_dir = default_dir
        else:
            document_dir = Path(directory_input).expanduser()

        # Reject relative paths to prevent accidental input.
        if not document_dir.is_absolute():
            print(
                "\nInvalid directory. Please enter an absolute path, "
                "such as ~/Documents/DocuForge."
            )
            continue

        document_dir = document_dir.resolve()

        # Ask before creating a new directory.
        if document_dir.exists() and not document_dir.is_dir():
            print("\nError: The selected path is a file, not a directory.")
            continue

        if not document_dir.exists():
            print(f"\nDirectory does not exist: {document_dir}")
            create = input("Create this directory? [y/N]: ").strip().lower()

            if create not in ("y", "yes"):
                print("Setup cancelled. No changes were made.")
                return

        # Confirm the final configuration.
        print(f"\nDocuForge will access:\n{document_dir}")

        confirm = input("Continue with this directory? [y/N]: ").strip().lower()

        if confirm not in ("y", "yes"):
            print("Setup cancelled. No changes were made.")
            return

        try:
            document_dir.mkdir(parents=True, exist_ok=True)

            CONFIG_DIR.mkdir(parents=True, exist_ok=True)

            import json

            config_content = (
                "[documents]\n"
                f"allowed_directory = {json.dumps(str(document_dir))}\n"
            )

            CONFIG_FILE.write_text(config_content, encoding="utf-8")

            print("\nDocuForge setup completed successfully!")
            print(f"Document directory: {document_dir}")
            print(f"Configuration: {CONFIG_FILE}")
            return

        except OSError as error:
            print(f"\nCould not configure directory: {error}")
            return


def install_cursor_mcp(document_dir: Path):
    """Register DocuForge with Cursor without overwriting other MCP servers."""

    cursor_config_dir = Path.home() / ".cursor"
    cursor_config_file = cursor_config_dir / "mcp.json"

    cursor_config_dir.mkdir(parents=True, exist_ok=True)

    # Load existing configuration, if present.
    if cursor_config_file.exists():
        try:
            config = json.loads(
                cursor_config_file.read_text(encoding="utf-8")
            )
        except json.JSONDecodeError as error:
            print(f"Invalid Cursor MCP configuration: {error}")
            print("Please fix mcp.json before continuing.")
            return
    else:
        config = {}

    if not isinstance(config, dict):
        print("Invalid Cursor configuration: expected a JSON object.")
        return

    # Preserve existing MCP server configurations.
    servers = config.setdefault("mcpServers", {})

    if not isinstance(servers, dict):
        print("Invalid Cursor configuration: mcpServers must be an object.")
        return

    # Build the DocuForge MCP configuration.
    servers["docuforge"] = {
        "command": sys.executable,
        "args": [
            "-m",
            "docuforge.mcp.server",
        ],
        "env": {
            "DOCUFORGE_ALLOWED_DIR": str(document_dir),
        },
    }

    # Write atomically to avoid leaving a partially written config.
    temporary_file = cursor_config_file.with_suffix(".json.tmp")

    try:
        temporary_file.write_text(
            json.dumps(config, indent=2) + "\n",
            encoding="utf-8",
        )
        temporary_file.replace(cursor_config_file)

        print("\nDocuForge MCP integration configured for Cursor!")
        print(f"Configuration: {cursor_config_file}")
        print(f"Python interpreter: {sys.executable}")
        print(f"Allowed documents: {document_dir}")
        print("\nRestart Cursor to load the MCP server.")

    except OSError as error:
        if temporary_file.exists():
            temporary_file.unlink()

        print(f"Could not update Cursor configuration: {error}")


def install_mcp(client: str):
    if client == "cursor":
        document_dir = get_document_directory()

        if document_dir is None or not document_dir.is_dir():
            print("DocuForge is not configured correctly.")
            print("Run 'docuforge setup' first.")
            return

        install_cursor_mcp(document_dir)
        return

    if client != "claude":
        print(f"Unsupported MCP client: {client}")
        return

    document_dir = get_document_directory()

    if document_dir is None or not document_dir.is_dir():
        print("DocuForge is not configured correctly.")
        print("Run 'docuforge setup' first.")
        return

    claude = shutil.which("claude")

    if not claude:
        print("Claude Code CLI was not found.")
        return

    base_command = [
        claude,
        "mcp",
        "add",
        "--transport", "stdio",
        "--scope", "user",
        "docuforge",
        "-e", f"DOCUFORGE_ALLOWED_DIR={document_dir}",
        "--",
        sys.executable,
        "-m", "docuforge.mcp.server",
    ]

    try:
        existing = subprocess.run(
            [claude, "mcp", "get", "docuforge"],
            capture_output=True,
            text=True,
        )

        if existing.returncode == 0:
            print("Existing DocuForge MCP registration found.")
            print("Removing old registration...")

            subprocess.run(
                [claude, "mcp", "remove", "docuforge"],
                check=True,
            )

        print("Installing DocuForge MCP integration...")
        subprocess.run(base_command, check=True)

        print("\nDocuForge MCP integration installed successfully!")

    except subprocess.CalledProcessError as error:
        print(f"\nMCP installation failed: {error}")

def main():
    parser = argparse.ArgumentParser(
        prog="docuforge",
        description="Local-first document intelligence for AI assistants",
    )

    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser(
        "setup",
        help="Configure DocuForge for your machine",
    )

    mcp_parser = subparsers.add_parser(
        "mcp",
        help="Manage MCP integration",
    )

    mcp_subparsers = mcp_parser.add_subparsers(
        dest="mcp_command"
    )

    install_parser = mcp_subparsers.add_parser(
        "install",
        help="Install DocuForge MCP integration",
    )

    install_parser.add_argument(
        "--client",
        choices=["claude", "cursor"],
        required=True,
    )

    args = parser.parse_args()

    if args.command == "setup":
        setup()

    elif args.command == "mcp" and args.mcp_command == "install":
        install_mcp(args.client)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
