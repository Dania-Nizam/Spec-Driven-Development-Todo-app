"""Argument parsing for the todo CLI."""

import argparse


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the todo CLI.

    Returns:
        Configured ArgumentParser for the todo application.
    """
    parser = argparse.ArgumentParser(
        prog="todo",
        description="A simple CLI todo application",
        epilog="Use 'todo <command> --help' for more information on a specific command.",
    )

    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s 0.1.0",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        title="commands",
        description="Available commands",
        required=True,
    )

    # Add command
    add_parser = subparsers.add_parser(
        "add",
        help="Add a new todo",
        description="Create a new todo item in your list",
    )
    add_parser.add_argument(
        "title",
        type=str,
        help="Title of the todo",
    )
    add_parser.add_argument(
        "-d",
        "--description",
        type=str,
        default="",
        help="Detailed description of the todo",
    )

    # List command
    list_parser = subparsers.add_parser(
        "list",
        help="List all todos",
        description="Display all todos in your list",
    )
    list_parser.add_argument(
        "-s",
        "--status",
        type=str,
        choices=["pending", "complete"],
        help="Filter by status (pending or complete)",
    )

    # Update command
    update_parser = subparsers.add_parser(
        "update",
        help="Update a todo",
        description="Modify an existing todo item",
    )
    update_parser.add_argument(
        "id",
        type=int,
        help="ID of the todo to update",
    )
    update_parser.add_argument(
        "-t",
        "--title",
        type=str,
        help="New title for the todo",
    )
    update_parser.add_argument(
        "-d",
        "--description",
        type=str,
        help="New description for the todo",
    )
    update_parser.add_argument(
        "-s",
        "--status",
        type=str,
        choices=["pending", "complete"],
        help="New status for the todo",
    )

    # Delete command
    delete_parser = subparsers.add_parser(
        "delete",
        help="Delete a todo",
        description="Remove a todo item from your list",
    )
    delete_parser.add_argument(
        "id",
        type=int,
        help="ID of the todo to delete",
    )

    return parser
