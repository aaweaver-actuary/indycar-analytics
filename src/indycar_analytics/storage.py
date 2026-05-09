from __future__ import annotations

from pathlib import Path
from typing import Protocol

from indycar_analytics.models import StoragePartition


class RawStorage(Protocol):
    def destination_for(self, partition: StoragePartition) -> Path: ...


def partition_directory(partition: StoragePartition) -> Path:
    return Path("data/raw") / Path(partition.relative_path())
