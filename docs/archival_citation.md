# Archival and Citation Policy

> **Release context:** Included in published NCMemSim v1.10.0. See [current platform status](platform_status.md) for implemented extensions and limits. Earlier phase/version statements identify their original checkpoint or retained default path.

## Published v1.12.0 citation

CITATION.cff records version 1.12.0, published 2026-12-04, with version DOI
[10.5281/zenodo.24834624](https://doi.org/10.5281/zenodo.24834624) and the separate Concept DOI.
Zenodo record 24834624 confirms version v1.12.0, publication date 2026-12-04,
Concept DOI 10.5281/zenodo.23078330 and the GitHub v1.12.0 tag link.
Verified against the public Zenodo API on 2026-12-08. The annotated tag and its
published artifacts retain their original identities.

## Published v1.11.0 citation

The retained CITATION.cff in `tests/fixtures/releases/v1_11_0` records the release dated 2026-11-16, version DOI [10.5281/zenodo.24273310](https://doi.org/10.5281/zenodo.24273310),
and the Concept DOI for all published versions.

## Published v1.10.0 citation

The historical citation for v1.10.0 dated 2026-11-05 is retained in
`tests/fixtures/releases/v1_10_0`.
Version DOI: [10.5281/zenodo.23973765](https://doi.org/10.5281/zenodo.23973765).
Zenodo API record 23973765 confirms version v1.10.0, publication date 2026-11-05,
Concept DOI 10.5281/zenodo.23078330 and the related GitHub v1.10.0 tag URL.
Verified through the public API on 2026-11-05. The historical v1.9 citation remains
in `tests/fixtures/releases/v1_9_0`; original tags/assets and S6 archive are unchanged.

## Current Zenodo archive

The project author confirmed the GitHub/Zenodo archive identifiers:

- [Concept DOI: 10.5281/zenodo.23078330](https://doi.org/10.5281/zenodo.23078330)
  represents all published versions and resolves to the latest archived release.
- [Version DOI: 10.5281/zenodo.23078331](https://doi.org/10.5281/zenodo.23078331)
  identifies v1.2.0 specifically and remains that version's identifier after later releases.

For reproducible research, cite the version-specific DOI and software version.
The project author confirmed [v1.3.0 DOI: 10.5281/zenodo.23079171](https://doi.org/10.5281/zenodo.23079171).
The published v1.3.0 citation recorded this specific DOI and the separate Concept DOI.
The project author confirmed the v1.4.0 version-specific DOI [10.5281/zenodo.23102549](https://doi.org/10.5281/zenodo.23102549).
The project author confirmed the v1.5.0 version-specific DOI [10.5281/zenodo.23189313](https://doi.org/10.5281/zenodo.23189313).
The author confirmed the v1.6.0 version-specific DOI [10.5281/zenodo.23235484](https://doi.org/10.5281/zenodo.23235484).
The published v1.7.0 citation dated 2026-10-12 records the author-confirmed version DOI [10.5281/zenodo.23316663](https://doi.org/10.5281/zenodo.23316663). Concept DOI remains separate.
Automated access to the Zenodo record was unavailable; the version DOI was supplied and confirmed by the project author.
The v1.6.0 citation and its confirmed DOI are retained in historical fixtures.
The v1.5.0 version-specific DOI remains the identifier of that published release. The published v1.4.0 DOI
remains independently citable; Concept DOI stays separate in identifiers. Earlier versions remain
independently citable. This metadata update does not move release tags or replace assets.

## Published v1.9.0 citation

The historical CITATION.cff describes published v1.9.0 dated 2026-10-26 and is retained in `tests/fixtures/releases/v1_9_0`.
Version DOI: [10.5281/zenodo.23664613](https://doi.org/10.5281/zenodo.23664613).
Zenodo API record 23664613 confirms version v1.9.0, publication date 2026-10-26,
Concept DOI 10.5281/zenodo.23078330 and the related GitHub v1.9.0 tag URL.
Verified on 2026-10-26. Concept DOI remains separate in identifiers.
The prior published citation declarations remain in `tests/fixtures/releases/v1_8_0`,
captured at the preparation checkpoint; original release tags/assets are unchanged.

## Published v1.8.0 citation

The archived v1.8 CITATION.cff describes published v1.8.0 dated 2026-10-20.
Version DOI: [10.5281/zenodo.23510004](https://doi.org/10.5281/zenodo.23510004); Concept DOI remains a separate identifier.
Zenodo API record 23510004 identifies version v1.8.0, publication date 2026-10-20
and the related GitHub tag URL. This was verified on 2026-10-21.
Published v1.7 citation declarations remain in historical fixtures. Metadata
closure does not move the v1.8 tag or replace release assets.

## Historical v1.0.0 policy

The following text records the policy at v1.0.0; its statements about the absence
of a DOI describe that historical checkpoint, not the current Zenodo archive.

This page records the approved archival and citation policy for v1.0.0. The
versioned GitHub release provides the exact source identity and distributable
artifacts. No DOI or external archival deposit is currently claimed.

The machine-readable policy is
[archival_citation.json](archival_citation.json).

## Approved policy

The first stable release cites and archives the exact final source identity used
for release. Before the tag is published, the project must retain evidence for:

- the exact final commit, tag and package version;
- the versioned GitHub source archive and built distributions;
- the final `CITATION.cff` contents;
- full local regression;
- strict documentation audit;
- clean installed wheel and source distributions;
- supported-runtime CI;
- remote documentation publication.

If an external archive service later assigns a DOI, it can be added to
`CITATION.cff` and the release documentation only after the identifier is visible
and verified. Until then, citation instructions refer to the repository, exact
software version and release identity. A DOI must never be invented or copied
from an unrelated publication.

## v1.0.0 citation state

Citation metadata is aligned with version `1.0.0`. The repository code URL is
`https://github.com/ocojocaru/NCMemSim`. `CITATION.cff` does not claim a DOI
because no external service has assigned one. Repository URL, exact version and
release identity form the current software citation.

## Explicit non-claims

Archival policy does not establish experimental calibration, manufactured
yield, all-device predictive validity or a publication claim. Those remain
governed by the approved scientific scope and retained source evidence.

The readiness matrix marks `archival_citation` as approved and
`ready_for_candidate=true` because every required final candidate check passed.
An optional future DOI deposit is independent of the v1.0.0 release gate.
