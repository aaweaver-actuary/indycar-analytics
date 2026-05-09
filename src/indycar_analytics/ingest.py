from __future__ import annotations

from typing import Protocol

from indycar_analytics.models import RawSessionMetadata, SessionType


class RawSessionSource(Protocol):
    def fetch_session_metadata(
        self,
        *,
        season: int,
        event_slug: str,
        session_type: SessionType,
    ) -> RawSessionMetadata: ...
