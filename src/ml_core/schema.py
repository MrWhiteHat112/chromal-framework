from pydantic import BaseModel, Field, field_validator
from typing import List, Optional

class AlloyComposition(BaseModel):
    Cr: float = Field(..., ge=0, le=100, description="Chromium weight percentage")
    Fe: float = Field(..., ge=0, le=100, description="Iron weight percentage")
    Ni: float = Field(..., ge=0, le=100, description="Nickel weight percentage")
    Al: float = Field(..., ge=0, le=100, description="Aluminum weight percentage")
    
    @field_validator('*', mode='before')
    @classmethod
    def check_sum(cls, v, info):
        # Note: Individual ge/le checks are handled by Field
        return v

    def validate_sum(self):
        total = self.Cr + self.Fe + self.Ni + self.Al
        if not (99.9 <= total <= 100.1):
            raise ValueError(f"Composition must sum to 100% (currently {total}%)")
        return True

class PredictionResult(BaseModel):
    composition: AlloyComposition
    dbtt_predicted: float
    uncertainty: Optional[float] = None
    
    @field_validator('dbtt_predicted')
    @classmethod
    def check_dbtt_bounds(cls, v):
        if v < -273.15:
            raise ValueError("DBTT cannot be below absolute zero")
        return v
