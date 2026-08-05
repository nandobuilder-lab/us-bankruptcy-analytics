"""
Publish the analysis database to the Evidence app, minus third-party macro data.

The Evidence dashboard is committed to a PUBLIC repository, and some FRED series
carry redistribution prohibitions:

  - BAMLH0A0HYM2 (ICE Data Indices): "Reproduction of this data in any form is
    prohibited except with the prior written permission of ICE Data Indices."
  - BAA10YM (Moody's): "MAY NOT BE COPIED ... REDISTRIBUTED ... WITHOUT MOODY'S
    PRIOR WRITTEN CONSENT."
  - UMCSENT (Univ. of Michigan): permitted but requires attribution.

Those two were dropped from the pipeline entirely in favour of NFCICREDIT
(Chicago Fed, public domain). This script is the second line of defence: no
`fred_*` table ever reaches the published database, whatever is loaded locally.
The dashboard queries only the bankruptcy tables, so nothing is lost.

Usage:
    python3 src/publish_evidence_db.py
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import duckdb

ROOT_DIR = Path(__file__).parent.parent
SOURCE_DB = ROOT_DIR / "data" / "bankruptcy.duckdb"
TARGET_DB = ROOT_DIR / "evidence-app" / "sources" / "bankruptcy" / "bankruptcy.duckdb"
SOURCE_MANIFEST = ROOT_DIR / "manifest.json"
TARGET_MANIFEST = ROOT_DIR / "evidence-app" / "pipeline" / "manifest.json"

# Any table matching these prefixes is stripped before publication.
RESTRICTED_PREFIXES = ("fred",)


def publish(source: Path = SOURCE_DB, target: Path = TARGET_DB) -> dict:
    if not source.exists():
        sys.exit(f"Source database not found: {source}")

    target.parent.mkdir(parents=True, exist_ok=True)

    # Build the published file FROM SCRATCH rather than copying and dropping.
    # DuckDB's VACUUM does not release pages back to the file, so a dropped
    # table can still be recoverable from the artifact. Creating a fresh
    # database and copying in only the allowed tables leaves nothing behind.
    src_con = duckdb.connect(str(source), read_only=True)
    all_tables = [
        t for (t,) in src_con.execute(
            "SELECT table_name FROM information_schema.tables WHERE table_schema='main' "
            "ORDER BY table_name"
        ).fetchall()
    ]
    src_con.close()

    keep = [t for t in all_tables if not t.lower().startswith(RESTRICTED_PREFIXES)]
    dropped = [t for t in all_tables if t.lower().startswith(RESTRICTED_PREFIXES)]

    if target.exists():
        target.unlink()
    for sidecar in (target.with_suffix(target.suffix + ".wal"),):
        if sidecar.exists():
            sidecar.unlink()

    con = duckdb.connect(str(target))
    con.execute(f"ATTACH '{source}' AS src (READ_ONLY)")
    for t in keep:
        con.execute(f'CREATE TABLE "{t}" AS SELECT * FROM src."{t}"')
    con.execute("DETACH src")
    con.execute("CHECKPOINT")

    remaining = [
        t for (t,) in con.execute(
            "SELECT table_name FROM information_schema.tables WHERE table_schema='main' "
            "ORDER BY table_name"
        ).fetchall()
    ]
    counts = {t: con.execute(f'SELECT count(*) FROM "{t}"').fetchone()[0] for t in remaining}
    con.close()

    leaked = [t for t in remaining if t.lower().startswith(RESTRICTED_PREFIXES)]
    if leaked:
        sys.exit(f"Restricted tables survived the strip: {leaked}")

    if SOURCE_MANIFEST.exists():
        shutil.copy2(SOURCE_MANIFEST, TARGET_MANIFEST)

    print(f"Published {source.name} -> {target}")
    print(f"  dropped:   {', '.join(dropped) if dropped else '(none)'}")
    print(f"  published: {len(remaining)} tables, {sum(counts.values()):,} rows")
    for t, n in counts.items():
        print(f"    {t:20s} {n:>9,}")
    print(f"  size:      {target.stat().st_size / 1e6:.1f} MB")
    return {"dropped": dropped, "tables": counts}


if __name__ == "__main__":
    publish()
