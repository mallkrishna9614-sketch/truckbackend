from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from database import get_db, engine
from models import Base
import crud

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "FreightSwarm Backend Running"}


@app.post("/driver")
def create_driver(
    name: str,
    city: str,
    truck_number: str,
    min_rate: float,
    db: Session = Depends(get_db)
):
    return crud.create_driver(
        db,
        name,
        city,
        truck_number,
        min_rate
    )


@app.get("/drivers")
def get_drivers(
    db: Session = Depends(get_db)
):
    return crud.get_drivers(db)
@app.post("/load")
def create_load(
    pickup: str,
    destination: str,
    weight: float,
    budget: float,
    db: Session = Depends(get_db)
):
    return crud.create_load(
        db,
        pickup,
        destination,
        weight,
        budget
    )
@app.get("/loads")
def get_loads(
    db: Session = Depends(get_db)
):
    return crud.get_loads(db)
@app.get("/driver/{driver_id}/matches")
def get_matches(
    driver_id: int,
    db: Session = Depends(get_db)
):
    return crud.get_driver_matches(
        db,
        driver_id
    )
@app.post("/accept-load")
def accept_load(
    driver_id: int,
    load_id: int,
    db: Session = Depends(get_db)
):
    return crud.accept_load(
        db,
        driver_id,
        load_id
    )
@app.get("/contracts")
def get_contracts(
    db: Session = Depends(get_db)
):
    return crud.get_contracts(db)
@app.get("/negotiate")
def negotiate(
    driver_min_rate: float,
    shipper_budget: float
):
    return crud.negotiate_price(
        driver_min_rate,
        shipper_budget
    )
@app.get("/trust-score")
def trust_score(
    completed_trips: int,
    cancelled_trips: int
):
    return {
        "trust_score":
        crud.calculate_trust_score(
            completed_trips,
            cancelled_trips
        )
    }
@app.get("/dashboard")
def dashboard(
    db: Session = Depends(get_db)
):
    return crud.dashboard_stats(db)
@app.get("/simulate")
def simulate():
    return crud.simulate_swarm()