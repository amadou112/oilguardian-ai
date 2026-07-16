import uuid
from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.models.asset import AssetCriticality, AssetStatus


class AssetBase(BaseModel):
    asset_code: str = Field(min_length=1, max_length=80)
    name: str = Field(min_length=1, max_length=255)
    asset_type: str = Field(min_length=1, max_length=100)
    location: str = Field(min_length=1, max_length=255)
    facility_name: str | None = Field(default=None, max_length=255)
    manufacturer: str | None = Field(default=None, max_length=255)
    model: str | None = Field(default=None, max_length=255)
    installation_date: date | None = None
    status: AssetStatus = AssetStatus.OPERATIONAL
    criticality: AssetCriticality = AssetCriticality.MEDIUM
    health_score: float = Field(default=100.0, ge=0, le=100)
    risk_score: float = Field(default=0.0, ge=0, le=100)
    last_inspection_date: date | None = None
    next_inspection_date: date | None = None

    @model_validator(mode="after")
    def validate_inspection_dates(self):
        if (
            self.last_inspection_date
            and self.next_inspection_date
            and self.next_inspection_date < self.last_inspection_date
        ):
            raise ValueError("next inspection date cannot precede last inspection date")
        return self


class AssetCreate(AssetBase):
    pass


class AssetUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    asset_type: str | None = Field(default=None, min_length=1, max_length=100)
    location: str | None = Field(default=None, min_length=1, max_length=255)
    facility_name: str | None = Field(default=None, max_length=255)
    manufacturer: str | None = Field(default=None, max_length=255)
    model: str | None = Field(default=None, max_length=255)
    installation_date: date | None = None
    status: AssetStatus | None = None
    criticality: AssetCriticality | None = None
    health_score: float | None = Field(default=None, ge=0, le=100)
    risk_score: float | None = Field(default=None, ge=0, le=100)
    last_inspection_date: date | None = None
    next_inspection_date: date | None = None

    @model_validator(mode="after")
    def validate_inspection_dates(self):
        if (
            self.last_inspection_date
            and self.next_inspection_date
            and self.next_inspection_date < self.last_inspection_date
        ):
            raise ValueError("next inspection date cannot precede last inspection date")
        return self


class AssetRead(AssetBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    organization_id: uuid.UUID
    ai_recommendation: str | None
    created_at: datetime
    updated_at: datetime


class AssetList(BaseModel):
    items: list[AssetRead]
    total: int
    page: int
    page_size: int
