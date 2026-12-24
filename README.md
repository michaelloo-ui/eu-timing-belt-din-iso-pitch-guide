# Industrial Synchronous Timing Belt Pitch & Tooth Geometry Reference (ISO 13050 / DIN 7721 / ISO 5296 / DIN 7719)

> Open-data engineering reference tables, CSV/JSON metric specification datasets, multilingual industrial terminology (EN / DE / ES / FR), and a zero-dependency Python verification CLI — maintained by **[SyncBelts](https://syncbelts.eu/en/)** (industrial supply desk of **TCS NEXUS, S.L.**, Valencia, Spain · EU VIES `ESB27533330`).

## What Is Included

- `data/flagship_metric_specifications.csv` & `.json` — Structured metric technical specifications (`18` industrial reference configurations, zero pricing, strictly technical engineering fields).
- `tools/belt_pitch_calculator.py` — Zero-dependency Python 3 engineering calculator for quick bench/workshop verification.
- `docs/multilingual_glossary_en_de_es_fr.md` — Verified English, German, Spanish, and French industrial terminology across all product families and standards.
- Interactive web calculators, vector engineering drawings, and printable single-page A4 technical datasheets are hosted live at **[https://syncbelts.eu/en/](https://syncbelts.eu/en/)** (also in [Deutsch](https://syncbelts.eu/de/), [Español](https://syncbelts.eu/es/), and [Français](https://syncbelts.eu/fr/)).

## Quick CLI Usage

```bash
python3 tools/belt_pitch_calculator.py --help
python3 tools/belt_pitch_calculator.py
```

## DIN / ISO Industrial Synchronous Belt Profile Geometry

| Profile | Pitch (mm) | 10 Pitches (mm) | Tooth / Total Height (mm) | Standard | Cord |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `HTD-3M` | 3.0 | 30.00 | 1.17 / 2.4 | ISO 13050 | Fiberglass |
| `HTD-5M` | 5.0 | 50.00 | 2.06 / 3.8 | ISO 13050 | Fiberglass |
| `HTD-8M` | 8.0 | 80.00 | 3.38 / 6.0 | ISO 13050 | Fiberglass |
| `HTD-14M` | 14.0 | 140.00 | 6.02 / 10.0 | ISO 13050 | Heavy Fiberglass |
| `AT10` | 10.0 | 100.00 | 2.5 / 4.5 | Metric AT Profile | Galvanized Steel |
| `T10` | 10.0 | 100.00 | 2.5 / 4.5 | DIN 7721 | Galvanized Steel |
| `S8M` | 8.0 | 80.00 | 3.05 / 5.3 | ISO 13050 / STD (JIS) | Fiberglass |
| `XL` | 5.08 | 50.80 | 1.27 / 2.3 | ISO 5296 | Fiberglass |
| `L` | 9.525 | 95.25 | 1.91 / 3.6 | ISO 5296 | Fiberglass |
| `H` | 12.7 | 127.00 | 2.29 / 4.3 | ISO 5296 | Fiberglass |
| `D-HTD-8M` | 8.0 | 80.00 | 3.38 / 8.2 | ISO 13050 | Central Fiberglass |
| `AT5` | 5.0 | 50.00 | 1.2 / 2.7 | Metric AT Profile | Galvanized Steel |


## Deep Engineering Guides (EN / DE / ES / FR)

- [HTD (5M/8M) vs. AT10 vs. T10 Tooth Profiles: Pitch, Backlash & Pulley Interchangeability](https://syncbelts.eu/en/guides/htd-vs-at10-t10-tooth-profiles-interchangeability/)
- [Fiberglass vs. Galvanized Steel vs. Aramid Cords: Choosing Tension Members for Industrial Drives](https://syncbelts.eu/en/guides/fiberglass-vs-steel-vs-aramid-timing-belt-cords/)
- [Open-Ended Rolls vs. Welded Endless vs. Molded Truly Endless PU Belts: Tensile Trade-Offs](https://syncbelts.eu/en/guides/open-ended-vs-welded-vs-molded-endless-pu-belts/)
- [EPDM Raw-Edge Cogged Variable-Speed Belts: Diagnosing Pulley Groove Wear & Heat Fatigue](https://syncbelts.eu/en/guides/epdm-variable-speed-belts-grooves-heat-fatigue/)
- [Preventing Tooth Shear, Edge Fraying & Premature Cord Snap: Alignment & Tensioning Checklist](https://syncbelts.eu/en/guides/timing-belt-tooth-shear-edge-fraying-tension-checklist/)
- [Neutral & Private-Label Timing Belt Wholesale for European Industrial Distributors (MRO)](https://syncbelts.eu/en/guides/neutral-private-label-timing-belt-wholesale-eu-distributors/)

## Open Technical Resources

- **Live Web Reference & Calculators**: https://syncbelts.eu/en/
- **Machine-Readable Knowledge Base (`llms.txt`)**: https://syncbelts.eu/llms.txt
- **Full Technical Specification Dump (`llms-full.txt`)**: https://syncbelts.eu/llms-full.txt
- **European B2B Supply & Ordering Documentation**: https://syncbelts.eu/en/eu-b2b-ordering/

---

*Maintained by SyncBelts — TCS NEXUS, S.L., Calle Turia 53, Bajo Izquierda, 46008 Valencia, Spain (EU VIES: `ESB27533330` · Technical Desk: `info@syncbelts.eu`). All third-party OEM names or standard references are cited strictly for dimensional and engineering compatibility identification.*
