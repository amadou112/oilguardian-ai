from datetime import date

import pytest
from pydantic import ValidationError

from app.models.asset import AssetCriticality, AssetStatus
from app.schemas.asset import AssetCreate, AssetUpdate


def valid_asset(**overrides):
    values = {
        "asset_code": "PUMP-DEMO-001",
        "name": "Synthetic Transfer Pump",
        "asset_type": "pump",
        "location": "Fictional North Processing Area",
    }
    values.update(overrides)
    return AssetCreate(**values)


def test_asset_defaults_are_safe_and_operational():
    asset = valid_asset()
    assert asset.status is AssetStatus.OPERATIONAL
    assert asset.criticality is AssetCriticality.MEDIUM
    assert asset.health_score == 100
    assert asset.risk_score == 0


@pytest.mark.parametrize("field,value", [("health_score", -1), ("health_score", 101), ("risk_score", -1), ("risk_score", 101)])
def test_asset_scores_must_be_percentages(field, value):
    with pytest.raises(ValidationError):
        valid_asset(**{field: value})


def test_next_inspection_cannot_precede_last_inspection():
    with pytest.raises(ValidationError, match="next inspection date"):
        valid_asset(last_inspection_date=date(2026, 7, 10), next_inspection_date=date(2026, 7, 9))


def test_asset_update_rejects_empty_name():
    with pytest.raises(ValidationError):
        AssetUpdate(name="")
