from __future__ import annotations

from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, Field


class SessionType(StrEnum):
    PRACTICE = "practice"
    QUALIFYING = "qualifying"
    WARMUP = "warmup"
    RACE = "race"


class SourceSystem(StrEnum):
    INDYCARPY = "indycarpy"
    FIXTURE = "fixture"


class StoragePartition(BaseModel):
    season: int = Field(ge=1900)
    event_slug: str = Field(min_length=1)
    session_type: SessionType

    def relative_path(self) -> str:
        return "/".join(
            (
                f"season={self.season}",
                f"event={self.event_slug}",
                f"session_type={self.session_type.value}",
            )
        )


class RawSessionMetadata(BaseModel):
    season: int = Field(ge=1900)
    event_name: str = Field(min_length=1)
    event_slug: str = Field(min_length=1)
    session_name: str = Field(min_length=1)
    session_type: SessionType
    source: SourceSystem
    source_identifier: str = Field(min_length=1)
    retrieved_at: datetime
    partition: StoragePartition
