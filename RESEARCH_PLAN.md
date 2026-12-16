# Mission 07 — Astronomy batch research readiness

Reserved repository. The founder requested preparation for one Gemini Deep Research handoff across five Fundamental Sciences. This is a scope proposal only; no activation or scientific content, data, code, workflows, licenses or releases. Explicit activation approval and the central registry change are required before implementation.

| Planned concept ID | English | Indonesian | Prerequisites |
|---|---|---|---|
| astronomy.fundamentals.scales-distances | Astronomical scales and distances | Skala dan jarak astronomis | physics.measurement.si-units; math.algebra.linear-equations |
| astronomy.mechanics.gravitation-orbits | Gravitation and orbital motion | Gravitasi dan gerak orbit | astronomy.fundamentals.scales-distances; physics.mechanics.newtons-second-law; physics.mechanics.energy-conservation |
| astronomy.planetary.solar-system | Solar system and planetary properties | Tata surya dan sifat planet | astronomy.mechanics.gravitation-orbits |
| astronomy.stellar.stars-evolution | Stellar properties and evolution | Sifat dan evolusi bintang | astronomy.fundamentals.scales-distances; astronomy.planetary.solar-system |
| astronomy.extragalactic.galaxies | Galaxies and large-scale structure | Galaksi dan struktur skala besar | astronomy.stellar.stars-evolution |
| astronomy.cosmology.expansion | Cosmology and cosmic expansion | Kosmologi dan ekspansi alam semesta | astronomy.extragalactic.galaxies; math.functions.linear-functions |

Use the single Gemini prompt (linked below) and the full planned inventory in central Science. No separate Deep Research task is needed for this domain. ChatGPT does not conduct the research. The [candidate Core 1.1.0 contract](https://github.com/AZWORXSCIENCE/core/blob/16d090220a187edf243872b5ce0cd663b1ad7dd5/contracts/concept.schema.v1.1.0.json) supports the prefix astronomy.; actual merged revision must be pinned before integration. All future drafts L0 / NOASSERTION with sources and provenance. Human scientific/reuse-rights reviews are deferred on owner instruction; no human certification or blanket grant is implied. Safe bounded virtual education only.

- [Unified prompt](https://github.com/AZWORXSCIENCE/science/blob/82a77f3ac3baf70677a04e3f9ccb8ba47d58cde8/proposals/mission-07-fundamentals-gemini-prompt.md)
- [Inventory](https://github.com/AZWORXSCIENCE/science/blob/82a77f3ac3baf70677a04e3f9ccb8ba47d58cde8/proposals/mission-07-fundamentals-inventory.json)
- [Batch plan](https://github.com/AZWORXSCIENCE/science/blob/82a77f3ac3baf70677a04e3f9ccb8ba47d58cde8/proposals/mission-07-fundamentals-batch.md)

Next: owner runs Gemini and supplies output; central activation approval, Core merge/readback and scoped integration PR remain separate gates.
