# Does the earlier roll association survive body-axis measurement?

## Before scoring

The plan's SHA-256 for the repository's attachment estimates omitted a zero.
The scorer confirmed both synthetic rotations and stopped at this version
check before reading any coda rows or motion. The deployments.csv bytes
at the base commit have SHA-256
a0b497060102af95b64392ffe0b38e2e4267d6804df58b6800853fcb45f6a4ee.
Both implementations use this digest. The pinned table, selection bounds
and plan remain as recorded.

The next invocation stopped at the tag-position table pin, also before
reading any coda rows or motion. The plan omitted a 9 from the
bouts.csv SHA-256. The base commit gives faf61709c988ef26cd5a9019e7b5c36bb6b00c11999d3c6b68fd3c67c4316ae7.
The tag-position sensitivity uses exactly that table as specified.
