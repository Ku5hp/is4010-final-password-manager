"""Command-line interface for the password manager."""
from __future__ import annotations

import getpass
from pathlib import Path
from typing import Optional

import click

from .storage import Storage
from .utils import generate_password


DEFAULT_DATA = Path("data/data.enc")
DEFAULT_SALT = Path("data/salt.bin")


@click.group()
def main() -> None:
    """Simple encrypted password manager."""
    pass


@main.command()
def init() -> None:
    """Initialize an encrypted password store."""
    click.echo("Initializing password store.")
    # use click.prompt for hidden input so CliRunner tests can provide stdin
    password = click.prompt("Master password", hide_input=True, confirmation_prompt=True)
    s = Storage(DEFAULT_DATA, DEFAULT_SALT)
    s.initialize(password)
    click.echo("Initialized and created encrypted store at data/")


@main.command()
@click.option("--name", prompt=True, help="Name/key for the credential (e.g. 'github')")
@click.option("--username", prompt=True, help="Username or email")
@click.option("--password", default=None, help="Password (leave empty to generate)")
@click.option("--notes", default=None, help="Optional notes")
def add(name: str, username: str, password: Optional[str], notes: Optional[str]) -> None:
    """Add a credential to the store."""
    if not password:
        password = generate_password(16)
        click.echo(f"Generated password: {password}")
    master = click.prompt("Master password", hide_input=True)
    s = Storage(DEFAULT_DATA, DEFAULT_SALT)
    try:
        s.add_entry(master, name, username, password, notes)
    except FileNotFoundError:
        click.echo("Store not initialized. Run `init` first.")
        raise SystemExit(1)
    click.echo(f"Saved entry '{name}'")


@main.command()
@click.argument("name")
@click.option("--show", is_flag=True, help="Show password in clear text")
def get(name: str, show: bool) -> None:
    """Retrieve a credential by name."""
    master = click.prompt("Master password", hide_input=True)
    s = Storage(DEFAULT_DATA, DEFAULT_SALT)
    try:
        entry = s.get_entry(master, name)
    except FileNotFoundError:
        click.echo("Store not initialized. Run `init` first.")
        raise SystemExit(1)
    except KeyError:
        click.echo(f"Entry '{name}' not found.")
        raise SystemExit(1)
    click.echo(f"Name: {name}")
    click.echo(f"Username: {entry.get('username')}")
    pwd = entry.get('password') if show else '••••••••'
    click.echo(f"Password: {pwd}")
    if entry.get('notes'):
        click.echo(f"Notes: {entry.get('notes')}")


@main.command(name="list")
def _list() -> None:
    """List saved entry names."""
    master = click.prompt("Master password", hide_input=True)
    s = Storage(DEFAULT_DATA, DEFAULT_SALT)
    try:
        data = s.list_entries(master)
    except FileNotFoundError:
        click.echo("Store not initialized. Run `init` first.")
        raise SystemExit(1)
    if not data:
        click.echo("No entries saved.")
        return
    for k in sorted(data.keys()):
        click.echo(k)


@main.command()
@click.argument("name")
def delete(name: str) -> None:
    """Delete an entry by name."""
    master = click.prompt("Master password", hide_input=True)
    s = Storage(DEFAULT_DATA, DEFAULT_SALT)
    try:
        s.delete_entry(master, name)
    except FileNotFoundError:
        click.echo("Store not initialized. Run `init` first.")
        raise SystemExit(1)
    except KeyError:
        click.echo(f"Entry '{name}' not found.")
        raise SystemExit(1)
    click.echo(f"Deleted '{name}'")


@main.command()
@click.option("--length", default=16, show_default=True, help="Length of generated password")
@click.option("--no-symbols", is_flag=True, help="Do not include punctuation symbols")
def generate(length: int, no_symbols: bool) -> None:
    """Print a generated secure password."""
    pwd = generate_password(length, use_symbols=not no_symbols)
    click.echo(pwd)
