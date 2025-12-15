from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional, Literal

from kalkulacka import (
    compute_lump_sum,
    compute_renta,
    LumpSumInput,
    RentaInput,
    InvestmentType
)

app = FastAPI()

GoalType = Literal["lump_sum", "renta"]
InvType = Literal["one_time", "monthly", "combined"]

class CalcRequest(BaseModel):
    goal_type: GoalType
    investment_type: InvType

    # společné
    one_time_investment: float = 0.0

    # lump_sum
    target_amount: Optional[float] = None
    years: Optional[float] = None
    annual_rate_accum: Optional[float] = None  # DECIMAL (0.07)

    # renta
    monthly_rent: Optional[float] = None
    years_rent: Optional[float] = None
    annual_rate_rent: Optional[float] = None   # DECIMAL (0.04)
    years_saving: Optional[float] = None


@app.post("/calculate")
def calculate(data: CalcRequest):
    inv_type = InvestmentType(data.investment_type)

    if data.goal_type == "lump_sum":
        result = compute_lump_sum(
            LumpSumInput(
                target_amount=float(data.target_amount),
                years=float(data.years),
                annual_rate_accum=float(data.annual_rate_accum),
                investment_type=inv_type,
                one_time_investment=float(data.one_time_investment or 0.0),
            )
        )
        return result

    result = compute_renta(
        RentaInput(
            monthly_rent=float(data.monthly_rent),
            years_rent=float(data.years_rent),
            annual_rate_rent=float(data.annual_rate_rent),
            years_saving=float(data.years_saving),
            annual_rate_accum=float(data.annual_rate_accum),
            investment_type=inv_type,
            one_time_investment=float(data.one_time_investment or 0.0),
        )
    )
    return result
