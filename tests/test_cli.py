from click.testing import CliRunner

from password_manager.cli import main


def test_cli_init_and_add_list_get(tmp_path, monkeypatch):
    runner = CliRunner()
    # use isolated filesystem for CLI commands so data/ will be local
    with runner.isolated_filesystem(temp_dir=str(tmp_path)):
        # init
        result = runner.invoke(main, ["init"], input="masterpass\nmasterpass\n")
        assert result.exit_code == 0
        # add (provide prompts). Order: name -> username -> (password generated) -> master password
        inputs = "site\nuser@example.com\nmasterpass\n"
        result = runner.invoke(main, ["add"], input=inputs)
        assert result.exit_code == 0
        # list
        result = runner.invoke(main, ["list"], input="masterpass\n")
        assert result.exit_code == 0
        assert "site" in result.output
        # get (masked)
        result = runner.invoke(main, ["get", "site"], input="masterpass\n")
        assert result.exit_code == 0
        assert "Username" in result.output
