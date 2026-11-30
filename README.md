# sahel-gazetteer
Place name verification for Mali, Burkina Faso and Niger

Place names in Sahel news and reports are ambiguous: the same name can refer to several villages, and one place can be spelled many ways (Latin, French, transliterated Arabic or local-language forms). This project builds a clean, reproducible gazetteer for Mali from open data and a baseline that links a place-name mention to the most likely gazetteer entry.

> **Status: early skeleton.** The ingest step and tests run. Place-name disambiguation, the PostGIS joins and the datasheet are in progress (see Roadmap).

![Result figure placeholder: gazetteer entries by admin region and feature type](docs/figures/gazetteer_overview.png)

*(Figure to be added once the first ingest run is complete.)*

## Run it in three commands

```bash
git clone https://github.com/samlan/sahel-gazetteer.git && cd sahel-gazetteer
uv sync
uv run pytest
```

Then, to build the sample gazetteer:

```bash
uv run python -m sahel_gazetteer.ingest --config config/mali_sample.toml
```

## Data sources and licences

| Source | Use | Licence / terms |
|---|---|---|
| [GeoNames](https://www.geonames.org/) | Place names, alternate names, coordinates | CC BY 4.0, attribution required |
| [OpenStreetMap](https://www.openstreetmap.org/) (planned) | Settlements and boundaries | ODbL 1.0, attribution and share-alike |

Only a small Mali sample is stored in `data/`. Full downloads are fetched on demand and are not committed. No personal data is stored. No event-level conflict data (for example ACLED) is redistributed here. Check each source's current terms before reusing.

## Layout

```
src/sahel_gazetteer/   pipeline code
tests/                 unit tests
config/                run configuration, kept apart from code
data/                  small sample data only
notebooks/             exploration
docs/                  datasheet and method note (in progress)
```

## Method (summary)

1. Download and filter GeoNames to Mali populated places and admin units.
2. Normalise names (case, diacritics, common French/Arabic transliteration variants) and keep alternate names as separate searchable forms.
3. Deduplicate entries by name and distance.
4. Baseline linker (planned): exact and fuzzy name match, ranked by feature type and administrative context, with a stated metric and error analysis.

## Limitations

- Coverage and spelling of small settlements in GeoNames and OSM are uneven, especially in the north and centre of Mali.
- Coordinates for some settlements are approximate or out of date.
- Transliteration variants are handled by simple rules and will miss some spellings.
- Not yet evaluated: there are no accuracy figures until the baseline linker and a labelled test set exist.

## Roadmap

- [x] Repository template, pinned environment, CI
- [ ] Ingest and clean Mali sample (in progress)
- [ ] PostGIS spatial joins
- [ ] Baseline place-name linker with metric and error analysis
- [ ] Datasheet in `docs/`

## Licence

Code: MIT (see `LICENSE`). Data: see the table above.

## Author

Sam Lando. This is a personal project built in my own time. It uses only public data and does not use or represent any employer's material.
