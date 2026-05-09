from datetime import UTC, datetime

from indycar_analytics.models import RawSessionMetadata, SessionType, SourceSystem, StoragePartition
from indycar_analytics.storage import partition_directory


def test_storage_partition_maps_to_phase1_raw_layout() -> None:
    partition = StoragePartition(
        season=2026,
        event_slug="Indy_500",
        session_type=SessionType.PRACTICE,
    )

    assert partition.relative_path() == "season=2026/event=Indy_500/session_type=practice"
    assert str(partition_directory(partition)) == "data/raw/season=2026/event=Indy_500/session_type=practice"


def test_raw_session_metadata_carries_partition_contract() -> None:
    partition = StoragePartition(
        season=2026,
        event_slug="Indy_500",
        session_type=SessionType.QUALIFYING,
    )

    metadata = RawSessionMetadata(
        season=2026,
        event_name="Indy 500",
        event_slug="Indy_500",
        session_name="Fast Friday",
        session_type=SessionType.QUALIFYING,
        source=SourceSystem.FIXTURE,
        source_identifier="fixture://indy-500/fast-friday",
        retrieved_at=datetime(2026, 5, 9, tzinfo=UTC),
        partition=partition,
    )

    assert metadata.partition == partition
    assert metadata.source is SourceSystem.FIXTURE
