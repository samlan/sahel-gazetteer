"""Ingest GeoNames-format records and build a cleaned gazetteer sample.

GeoNames data is CC BY 4.0 (attribution required). Check current terms before reuse.
"""

from __future__ import annotations

import argparse
import csv
import tomllib
import unicodedata
from dataclasses import dataclass
from pathlib import Path

# Column order of the GeoNames tab-separated dump (first columns used here).
GEONAMES_COLUMNS = (
    "geonameid", "name", "asciiname", "alternatenames", "latitude", "longitude",
    "feature_class", "feature_code", "country_code",
)


@dataclass(frozen=True)
class Place:
    geonameid: int
    name: str
    alternates: tuple[str, ...]
    lat: float
    lon: float
    feature_code: str


def normalise(name: str) -> str:
    """Lower-case, strip diacritics and collapse whitespace for matching."""
    decomposed = unicodedata.normalize("NFKD", name)
    stripped = "".join(c for c in decomposed if not unicodedata.combining(c))
    return " ".join(stripped.lower().split())


def parse_geonames(path: Path, country: str = "ML") -> list[Place]:
    """Read populated places (feature class P) for one country from a GeoNames dump."""
    places: list[Place] = []
    with path.open(encoding="utf-8", newline="") as fh:
        for row in csv.reader(fh, delimiter="\t"):
            rec = dict(zip(GEONAMES_COLUMNS, row, strict=False))
            if rec.get("country_code") != country or rec.get("feature_class") != "P":
                continue
            alternates = tuple(a for a in rec["alternatenames"].split(",") if a)
            places.append(
                Place(
                    geonameid=int(rec["geonameid"]),
                    name=rec["name"],
                    alternates=alternates,
                    lat=float(rec["latitude"]),
                    lon=float(rec["longitude"]),
                    feature_code=rec["feature_code"],
                )
            )
    return places


def build_index(places: list[Place]) -> dict[str, list[int]]:
    """Map each normalised name or alternate to the matching geoname ids."""
    index: dict[str, list[int]] = {}
    for p in places:
        for form in {normalise(p.name), *(normalise(a) for a in p.alternates)}:
            index.setdefault(form, []).append(p.geonameid)
    return index


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    args = parser.parse_args()
    cfg = tomllib.loads(args.config.read_text(encoding="utf-8"))
    places = parse_geonames(Path(cfg["input"]), cfg.get("country", "ML"))
    index = build_index(places)
    ambiguous = sum(1 for ids in index.values() if len(ids) > 1)
    print(f"{len(places)} places, {len(index)} name forms, {ambiguous} ambiguous")


if __name__ == "__main__":
    main()
