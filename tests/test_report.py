from awsummary.report.generator import (
    generate_markdown_report,
    sign_report,
)


def test_sign_report_returns_signature():
    signature = sign_report(
        "hello",
        "secret",
    )

    assert isinstance(signature, str)
    assert len(signature) == 64


def test_sign_report_without_secret():
    signature = sign_report(
        "hello",
        None,
    )

    assert signature == "UNSIGNED"


def test_generate_markdown_report():
    report = generate_markdown_report(
        inventory={
            "ec2": {
                "count": 1,
            }
        },
        hmac_secret="secret",
    )

    assert "# AWS Summary Report" in report
    assert "Signature" in report
    assert '"count": 1' in report