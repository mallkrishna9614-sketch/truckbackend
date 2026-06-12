from sqlalchemy.orm import Session
from models import Driver, Load
from models import Contract


def create_driver(
    db: Session,
    name: str,
    city: str,
    truck_number: str,
    min_rate: float
):
    driver = Driver(
        name=name,
        city=city,
        truck_number=truck_number,
        min_rate=min_rate
    )

    db.add(driver)
    db.commit()
    db.refresh(driver)

    return driver


def get_drivers(db: Session):
    return db.query(Driver).all()


def create_load(
    db: Session,
    pickup: str,
    destination: str,
    weight: float,
    budget: float
):
    load = Load(
        pickup=pickup,
        destination=destination,
        weight=weight,
        budget=budget
    )

    db.add(load)
    db.commit()
    db.refresh(load)

    return load


def get_loads(db: Session):
    return db.query(Load).all()
def get_driver_matches(
    db: Session,
    driver_id: int
):
    driver = db.query(Driver).filter(
        Driver.id == driver_id
    ).first()

    if not driver:
        return []

    return db.query(Load).filter(
        Load.pickup == driver.city,
        Load.budget >= driver.min_rate,
        Load.status == "AVAILABLE"
    ).all()
def accept_load(
    db: Session,
    driver_id: int,
    load_id: int
):
    load = db.query(Load).filter(
        Load.id == load_id
    ).first()

    if not load:
        return {"error": "Load not found"}

    load.status = "ASSIGNED"

    contract = Contract(
        driver_id=driver_id,
        load_id=load_id,
        final_rate=load.budget
    )

    db.add(contract)

    db.commit()

    db.refresh(contract)

    return contract
def get_contracts(db: Session):
    return db.query(Contract).all()
def negotiate_price(
    driver_min_rate: float,
    shipper_budget: float
):
    if driver_min_rate > shipper_budget:
        return {
            "success": False,
            "message": "No Agreement"
        }

    final_price = (
        driver_min_rate + shipper_budget
    ) / 2

    return {
        "success": True,
        "final_price": final_price
    }
def calculate_trust_score(
    completed_trips: int,
    cancelled_trips: int
):
    total = completed_trips + cancelled_trips

    if total == 0:
        return 100

    score = (
        completed_trips / total
    ) * 100

    return round(score, 2)
def dashboard_stats(db: Session):

    drivers = db.query(Driver).count()

    loads = db.query(Load).count()

    contracts = db.query(Contract).count()

    return {
        "drivers": drivers,
        "loads": loads,
        "contracts": contracts
    }
import random

def simulate_swarm():

    contracts = []

    for i in range(20):

        driver_min = random.randint(
            35,
            50
        )

        shipper_budget = random.randint(
            40,
            55
        )

        if shipper_budget >= driver_min:

            contracts.append({

                "truck_agent":
                f"Truck_{i}",

                "shipper_agent":
                f"Shipper_{i}",

                "agreed_price":
                round(
                    (
                        driver_min
                        + shipper_budget
                    ) / 2,
                    2
                )
            })

    return contracts
