def parse_channel_ids(raw_ids: list[str]) -> list[int]:
    return [int(cid) if cid.startswith("-100") else int(f"-100{cid}") for cid in raw_ids]
