from enum import Enum
from datetime import datetime
import sys
try:
    from pydantic import BaseModel, Field, model_validator, ValidationError
except ImportError:
    print("You need to install pydantic: pip install pydantic")
    sys.exit()


class ContactType(Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(max_length=500, default=None)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def check_rules(self):
        if not self.contact_id[:2] == "AC":
            raise ValueError('Contact ID must start with "AC" (Alien Contact)')
        if self.contact_type.value == "physical" and self.is_verified is False:
            raise ValueError("Physical contact reports must be verified")
        if self.contact_type.value == "telepathic" and self.witness_count < 3:
            raise ValueError("Telepathic contact requires "
                             "at least 3 witnesses")
        if self.signal_strength > 7 and self.message_received is None:
            raise ValueError("Strong signals (> 7.0) should include "
                             "received messages")
        return self


def main() -> None:
    print("Alien Contact Log Validation")
    print("======================================")

    try:
        alien_contact = AlienContact(contact_id="AC_2024_001",
                                     timestamp=datetime.now(),
                                     location="Area 51, Nevada",
                                     contact_type=ContactType.RADIO,
                                     signal_strength=8.5,
                                     duration_minutes=45,
                                     witness_count=5,
                                     message_received="Greetings from "
                                     "Zeta Reticulis")
        print("Valid contact report:")
        print(f"ID: {alien_contact.contact_id}")
        print(f"Type: {alien_contact.contact_type.value}")
        print(f"Location: {alien_contact.location}")
        print(f"Signal: {alien_contact.signal_strength}/10")
        print(f"Duration: {alien_contact.duration_minutes} minutes")
        print(f"Witnesses: {alien_contact.witness_count}")
        print(f"Message: '{alien_contact.message_received}'")
    except ValueError as error:
        print(error)

    print("\n======================================")
    print("Expected validation error:")
    try:
        invalid_contact = AlienContact(contact_id="AC_2024_001",
                                       timestamp=datetime.now(),
                                       location="Area 51, Nevada",
                                       contact_type=ContactType.TELEPATHIC,
                                       signal_strength=8.5,
                                       duration_minutes=45,
                                       witness_count=2,
                                       message_received="Greetings from "
                                       "Zeta Reticulis")
        print(invalid_contact)
    except ValidationError as error:
        print(error)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"Error: {error}")
