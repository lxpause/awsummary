from click.testing import CliRunner

from awsummary.cli import main


def test_cli_runs_and_creates_report(tmp_path):
    output_file = tmp_path / "report.md"

    runner = CliRunner()

    result = runner.invoke(
        main,
        [
            "--simulate",
            "--output",
            str(output_file),
        ],
    )

    assert result.exit_code == 0
    assert output_file.exists()

    content = output_file.read_text(encoding="utf-8")

    assert "AWS Summary Report" in content