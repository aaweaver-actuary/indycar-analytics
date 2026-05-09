from typer.testing import CliRunner

from indycar_analytics.cli import app


def test_phase1_cli_help_lists_placeholder_commands() -> None:
    runner = CliRunner()

    result = runner.invoke(app, ["--help"])

    assert result.exit_code == 0
    for command_name in ("ingest", "normalize", "build-marts", "report"):
        assert command_name in result.stdout
