import json
import os
import re

import click

from awsummary.inventory.ec2 import inventory_ec2
from awsummary.inventory.s3 import inventory_s3
from awsummary.report.generator import generate_markdown_report

SAFE_NAME = re.compile(r"^[a-zA-Z0-9._-]+$")


@click.command()
@click.option("--region", default=None)
@click.option("--simulate", is_flag=True, default=True)
@click.option("--output", default="report.md")
@click.option("--secret-env", default="AWSUMMARY_HMAC_KEY")
def main(region, simulate, output, secret_env):
    """
    AWS inventory summary tool.
    """

    if not SAFE_NAME.match(os.path.basename(output)):
        raise click.ClickException("Unsafe output filename")

    inventory = {
        "ec2": inventory_ec2(region=region, simulate=simulate),
        "s3": inventory_s3(simulate=simulate),
    }

    secret = os.getenv(secret_env)

    report = generate_markdown_report(
        inventory=inventory,
        hmac_secret=secret,
    )

    with open(output, "w", encoding="utf-8") as f:
        f.write(report)

    click.echo(f"Report written to {output}")