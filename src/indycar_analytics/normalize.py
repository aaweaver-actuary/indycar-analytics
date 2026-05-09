from __future__ import annotations

from typing import Protocol

from indycar_analytics.models import RawSessionMetadata


class SessionNormalizer(Protocol):
    def normalize(self, metadata: RawSessionMetadata) -> None: ...
