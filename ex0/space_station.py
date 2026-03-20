from datetime import datetime
import sys
try:
    from pydantic import BaseModel, Field, ValidationError
except ImportError:
    print("You need to install pydantic: pip install pydantic")
    sys.exit()


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: str | None = Field(max_length=200, default=None)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    valid_station = SpaceStation(station_id="ISS001",
                                 name="International Space Station",
                                 crew_size=6,
                                 power_level=85.5,
                                 oxygen_level=92.3,
                                 last_maintenance=datetime.now())
    print("Valid station created:")
    print(f"ID: {valid_station.station_id}")
    print(f"Name: {valid_station.name}")
    print(f"Crew: {valid_station.crew_size} people")
    print(f"Power: {valid_station.power_level}%")
    print(f"Oxygen: {valid_station.oxygen_level}%")
    if valid_station.is_operational:
        print("Status: Operational")
    else:
        print("Status: Not operational")

    print("\n========================================")
    print("Expected validation error:")
    try:
        invalid_station = SpaceStation(station_id="ISS001",
                                       name="International Space Station",
                                       crew_size=50,
                                       power_level=85.5,
                                       oxygen_level=92.3,
                                       last_maintenance=datetime.now())
        print(invalid_station)
    except ValidationError as error:
        print(error)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"Error {error}")
