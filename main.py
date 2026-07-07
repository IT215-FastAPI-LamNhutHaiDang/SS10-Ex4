from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import Session

from database import Base, engine, get_db

app = FastAPI()

class ShipmentModel(Base):
    __tablename__ = "shipments"

    id = Column(Integer, primary_key=True)
    tracking_code = Column(String(50), nullable=False)
    status = Column(String(50), nullable=False)


Base.metadata.create_all(bind=engine)

class ShipmentResponse(BaseModel):
    id: int
    tracking_code: str
    status: str

    model_config = ConfigDict(from_attributes=True)

@app.get(
    "/shipments/{shipment_id}",
    response_model=ShipmentResponse,
    status_code=status.HTTP_200_OK
)
def get_shipment(
    shipment_id: int,
    db: Session = Depends(get_db)
):

    shipment = (
        db.query(ShipmentModel)
        .filter(ShipmentModel.id == shipment_id)
        .first()
    )

    if shipment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shipment not found"
        )

    return shipment