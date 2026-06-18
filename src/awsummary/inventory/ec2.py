import boto3


def inventory_ec2(region=None, simulate=False):
    if simulate:
        return {
            "instances": [],
            "count": 0,
            "simulation": True,
        }

    client = boto3.client("ec2", region_name=region)

    paginator = client.get_paginator("describe_instances")

    instances = []

    for page in paginator.paginate():
        for reservation in page.get("Reservations", []):
            for instance in reservation.get("Instances", []):
                instances.append(
                    {
                        "instance_id": instance.get("InstanceId"),
                        "instance_type": instance.get("InstanceType"),
                        "state": instance.get("State", {}).get("Name"),
                    }
                )

    return {
        "instances": instances,
        "count": len(instances),
        "simulation": False,
    }