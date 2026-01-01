"""Integration tests for the CLI todo application."""

import subprocess
import sys


class TestCLIAdd:
    """Integration tests for the 'todo add' command."""

    def test_add_basic_todo(self) -> None:
        """Test adding a basic todo."""
        result = subprocess.run(
            [sys.executable, "-m", "src.cli", "add", "Buy groceries"],
            capture_output=True,
            text=True,
            cwd="/mnt/d/hactodo-app",
        )

        assert result.returncode == 0
        assert "Created todo" in result.stdout or "Added todo" in result.stdout
        assert "Buy groceries" in result.stdout

    def test_add_todo_with_description(self) -> None:
        """Test adding a todo with description."""
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "src.cli",
                "add",
                "Buy groceries",
                "--description",
                "Milk, eggs, bread",
            ],
            capture_output=True,
            text=True,
            cwd="/mnt/d/hactodo-app",
        )

        assert result.returncode == 0
        assert "Created todo" in result.stdout or "Added todo" in result.stdout

    def test_add_empty_title_fails(self) -> None:
        """Test that adding a todo with empty title fails."""
        result = subprocess.run(
            [sys.executable, "-m", "src.cli", "add", ""],
            capture_output=True,
            text=True,
            cwd="/mnt/d/hactodo-app",
        )

        assert result.returncode != 0
        assert "empty" in result.stderr.lower() or "cannot" in result.stderr.lower()


class TestCLILst:
    """Integration tests for the 'todo list' command."""

    def test_list_empty(self) -> None:
        """Test listing when no todos exist."""
        result = subprocess.run(
            [sys.executable, "-m", "src.cli", "list"],
            capture_output=True,
            text=True,
            cwd="/mnt/d/hactodo-app",
        )

        assert result.returncode == 0
        assert "no todos" in result.stdout.lower() or "empty" in result.stdout.lower()


class TestCLI:
    """General CLI integration tests."""

    def test_help_flag(self) -> None:
        """Test that --help flag works."""
        result = subprocess.run(
            [sys.executable, "-m", "src.cli", "--help"],
            capture_output=True,
            text=True,
            cwd="/mnt/d/hactodo-app",
        )

        assert result.returncode == 0
        assert "add" in result.stdout.lower() or "todo" in result.stdout.lower()

    def test_help_flag_for_subcommand(self) -> None:
        """Test that --help works for subcommands."""
        result = subprocess.run(
            [sys.executable, "-m", "src.cli", "add", "--help"],
            capture_output=True,
            text=True,
            cwd="/mnt/d/hactodo-app",
        )

        assert result.returncode == 0
