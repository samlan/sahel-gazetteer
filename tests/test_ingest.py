from pathlib import Path

from sahel_gazetteer.ingest import build_index, normalise, parse_geonames

SAMPLE = Path(__file__).parent.parent / "data" / "sample_geonames.tsv"


def test_normalise_strips_diacritics_and_case():
    assert normalise("  Ménaka ") == "menaka"


def test_parse_keeps_populated_places_for_country():
    assert len(parse_geonames(SAMPLE)) == 4


def test_ambiguous_name_maps_to_two_places():
    index = build_index(parse_geonames(SAMPLE))
    assert sorted(index["gao"]) == [2, 4]
