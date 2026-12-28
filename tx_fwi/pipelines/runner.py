# tx_fwi/runner.py
from __future__ import annotations

import argparse
from pathlib import Path
import pandas as pd

from tx_fwi.storage import Storage
from tx_fwi.registry.registry import Registry
from tx_fwi.components.base import RunContext

# Components
from tx_fwi.components.gaged import LocalGagedComponent
from tx_fwi.components.gaged_upstream import UpstreamGagedComponent
from tx_fwi.components.diversion import DiversionComponent
from tx_fwi.components.returns import ReturnComponent
from tx_fwi.components.ungaged import UngagedComponent
# ------------------------------------------------------------------
# DEFAULT PATHS (UNC-friendly)
# ------------------------------------------------------------------
DEFAULT_ROOT = Path(r"Documents/Git/FWI")

DEFAULT_WATERSHED_SHP = (
    DEFAULT_ROOT / "tx_fwi"/ "registry" / "watersheds" / "watersheds_registry.shp"
)

DEFAULT_UPSTREAM_JSON = (
    DEFAULT_ROOT / "tx_fwi"/ "registry"/ "upstream_gages.json"
)

DEFAULT_QUADS_CSV = (
    DEFAULT_ROOT / "quads.csv"
)
DEFAULT_TXRR_DIR = (
DEFAULT_ROOT / "Simulations"
)
#print(Path(DEFAULT_TXRR_DIR).exists())

# ------------------------------------------------------------------
# CONTEXT BUILDER
# ------------------------------------------------------------------
def build_context(
    root: Path = DEFAULT_ROOT,
    watershed_shp: Path = DEFAULT_WATERSHED_SHP,
    upstream_json: Path = DEFAULT_UPSTREAM_JSON,
    quads_csv: Path = DEFAULT_QUADS_CSV,
    txrr_dir=DEFAULT_TXRR_DIR
) -> RunContext:
    """
    Initialize storage + registry and wrap in RunContext
    """
    storage = Storage(root=root)

    registry = Registry(
        watershed_shp=watershed_shp,
        upstream_json=upstream_json,
        quads_csv = quads_csv,
        txrr_dir=txrr_dir
    )

    return RunContext(
        storage=storage,
        registry=registry,
    )


# ------------------------------------------------------------------
# MAIN PIPELINE
# ------------------------------------------------------------------
def run_all(start: str | None = None, end: str | None = None):
    """
    Run full update pipeline.

    Parameters
    ----------
    start : optional string date
    end : optional string date
    """

    print("Initializing context...")
    ctx = build_context()

    start_dt = pd.to_datetime(start).normalize() if start else None
    end_dt = pd.to_datetime(end).normalize() if end else None

    print(f"Start: {start_dt}")
    print(f"End: {end_dt}")

    # --------------------------------------------------------------
    # Component 1: Local gaged (watershed-level)
    # --------------------------------------------------------------
    #print("\nRunning local gaged component...")

    #comp_local = LocalGagedComponent(ctx)
    #n_local = comp_local.run(start=start_dt, end=end_dt)

    #print(f"Local gaged rows written: {n_local:,}")

    # --------------------------------------------------------------
    # Component 2: Upstream gaged (system-level)
    # --------------------------------------------------------------
    #print("\nRunning upstream gaged component...")

    #comp_upstream = UpstreamGagedComponent(ctx)
    #n_upstream = comp_upstream.run(start=start_dt, end=end_dt)

    #print(f"Upstream gaged rows written: {n_upstream:,}")
    
    # --------------------------------------------------------------
    # Component 3: Ungaged flow 
    # --------------------------------------------------------------
    #print("\nRunning ungaged flow component...")

    #comp_ungaged = UngagedComponent(ctx)
    #n_ungaged = comp_ungaged.run(start=start_dt, end=end_dt)
    #print(f"Ungaged rows added: {n_ungaged:,}")
    
    # --------------------------------------------------------------
    # Component 4: Diversion 
    # --------------------------------------------------------------
    #print("\nRunning diversion component...")

    #comp_diversion = DiversionComponent(ctx)
    #n_diversion = comp_diversion.run(start=start_dt, end=end_dt)

    #print(f"Diversion rows added: {n_diversion:,}")
    # --------------------------------------------------------------
    # Component 5: Return 
    # --------------------------------------------------------------
    print("\nRunning return component...")

    comp_return = ReturnComponent(ctx)
    n_return = comp_return.run(start=start_dt, end=end_dt)
    
    print(f"Return rows added: {n_return:,}")
    print("\nPipeline complete.")


# ------------------------------------------------------------------
# CLI ENTRYPOINT
# ------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(
        description="Run TX FWI update pipeline"
    )

    parser.add_argument(
        "--start",
        help="Start date (YYYY-MM-DD)",
        default=None,
    )

    parser.add_argument(
        "--end",
        help="End date (YYYY-MM-DD)",
        default=None,
    )

    args = parser.parse_args()

    run_all(start=args.start, end=args.end)


# ------------------------------------------------------------------
if __name__ == "__main__":
    main()
