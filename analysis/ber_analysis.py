"""Analyse VLC experiment CSV records.

Expected columns include:
  run_id, experiment, trial, distance_m, angle_deg, ambient_lux,
  bit_rate_bps, tx_bits, rx_compared_bits, bit_errors,
  tx_packets, rx_valid_packets, elapsed_s

This script processes recorded values only; it does not generate measurements.
Run: python analysis/ber_analysis.py experiments/data_template.csv
"""
from __future__ import annotations

import argparse
from pathlib import Path
import pandas as pd


def analyse(df: pd.DataFrame) -> pd.DataFrame:
    required = {"tx_bits", "bit_errors"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    out = df.copy()
    out["tx_bits"] = pd.to_numeric(out["tx_bits"], errors="coerce")
    out["bit_errors"] = pd.to_numeric(out["bit_errors"], errors="coerce")
    if "rx_compared_bits" in out:
        out["rx_compared_bits"] = pd.to_numeric(out["rx_compared_bits"], errors="coerce")

    denominator = out["rx_compared_bits"] if "rx_compared_bits" in out else out["tx_bits"]
    out["ber"] = out["bit_errors"] / denominator.where(denominator > 0)

    if {"tx_packets", "rx_valid_packets"} <= set(out.columns):
        txp = pd.to_numeric(out["tx_packets"], errors="coerce")
        rxp = pd.to_numeric(out["rx_valid_packets"], errors="coerce")
        out["packet_success_rate_percent"] = 100.0 * rxp / txp.where(txp > 0)

    if {"rx_compared_bits", "elapsed_s"} <= set(out.columns):
        bits = pd.to_numeric(out["rx_compared_bits"], errors="coerce")
        seconds = pd.to_numeric(out["elapsed_s"], errors="coerce")
        out["received_bit_rate_bps"] = bits / seconds.where(seconds > 0)

    # Approximate 95% upper BER bound when zero errors are observed.
    n = denominator.where(denominator > 0)
    out["ber_95pct_upper_if_zero_errors"] = 3.0 / n
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    data = pd.read_csv(args.csv_file)
    result = analyse(data)
    output = args.output or args.csv_file.with_name(args.csv_file.stem + "_analysis.csv")
    result.to_csv(output, index=False)
    print(f"Saved analysed records to: {output}")


if __name__ == "__main__":
    main()
