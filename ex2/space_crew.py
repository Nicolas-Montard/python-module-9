from enum import Enum
from datetime import datetime
import sys
import random
try:
    from pydantic import BaseModel, Field, model_validator, ValidationError
except ImportError:
    print("You need to install pydantic: pip install pydantic")
    sys.exit()


class Rank(Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1, le=10000)

    @model_validator(mode="after")
    def additional_verif(self):
        if self.mission_id[0] != "M":
            raise ValueError('Mission ID must start with "M"')
        if len([crew for crew in self.crew if crew.rank.value == "commander" or
                crew.rank.value == "captain"]) < 1:
            raise ValueError("The mission must have at least one Commander "
                             "or Captain")
        if self.duration_days > 365 and \
                not len([crew for crew in self.crew
                        if crew.years_experience >= 5]) >= len(self.crew) / 2:
            raise ValueError("Long missions (> 365 days) need 50% experienced "
                             "crew (5+ years)")
        for crew in self.crew:
            if not crew.is_active:
                raise ValueError("All crew members must be active")
        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")
    try:
        crew_valid = []
        for i in range(10):
            crew_valid.append(CrewMember(
                member_id=f"id_{i}",
                name=f"name_{i}",
                rank=random.choice(list(Rank)),
                age=i+18,
                specialization="truc",
                years_experience=10,
                is_active=True
            ))
        space_mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            duration_days=900,
            budget_millions=2500,
            launch_date=datetime.now(),
            crew=crew_valid
        )
        print("Valid mission created:")
        print(f"Mission: {space_mission.mission_name}")
        print(f"ID: {space_mission.mission_id}")
        print(f"Destination: {space_mission.destination}")
        print(f"Duration: {space_mission.duration_days} days")
        print(f"Budget: ${space_mission.budget_millions}M")
        print(f"Crew size: {len(space_mission.crew)}")
        print("Crew members:")
        for crew in space_mission.crew:
            print(f"- {crew.name} ({crew.rank.value}) - {crew.specialization}")
    except ValidationError as error:
        print(error)

    print("\n=========================================")
    print("Expected validation error:")
    try:
        crew_invalid = []
        for i in range(3):
            crew_invalid.append(CrewMember(
                member_id=f"id_{i}",
                name=f"name_{i}",
                rank=Rank.CADET,
                age=i+18,
                specialization="truc",
                years_experience=10,
                is_active=True
            ))
        space_mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            duration_days=900,
            budget_millions=2500,
            launch_date=datetime.now(),
            crew=crew_invalid
        )
    except ValidationError as error:
        print(error)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"Error: {error}")
