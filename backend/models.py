from sqlalchemy import Column, Integer, Float, String
from backend.database import Base

class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)

    person_age = Column(Integer)
    person_income = Column(Float)
    loan_amnt = Column(Float)

    prediction = Column(Integer)
    risk_category = Column(String)