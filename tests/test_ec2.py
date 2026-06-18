from awsummary.inventory.ec2 import inventory_ec2


def test_ec2_simulation_returns_empty_inventory():
    result = inventory_ec2(simulate=True)

    assert result["simulation"] is True
    assert result["count"] == 0
    assert result["instances"] == []