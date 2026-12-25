from decimal import Decimal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, field_serializer


class InsideTemperatureMeasurement(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    DeviceId: str = Field(alias="deviceId", pattern=r"\S")
    Type: str = Field(alias="type", pattern=r"\S")
    Location: str = Field(alias="location", pattern=r"\S")
    Value: Decimal = Field(alias="value", ge=0)
    Unit: str = Field(alias="unit", pattern=r"\S")
    Timestamp: AwareDatetime = Field(alias="timestamp")

    @field_serializer("Value")
    def serialize_value(self, value: Decimal) -> float:
        return float(value)
