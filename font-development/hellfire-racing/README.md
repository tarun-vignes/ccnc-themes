# Hellfire Racing — development prototype

This folder is a work in progress for font design review, not an installable ccNC theme. Its TrueType and OpenType files have passed the local checks described in [PRIVATE-TEST.md](PRIVATE-TEST.md), but have not been run in ccNC or tested on a vehicle. Only printable ASCII and the degree sign are covered. Font spacing, punctuation, and outlines require further review.

The repository's theme CI checks theme folders under `packs/`; it does not validate this standalone prototype or establish device compatibility. See [PROVENANCE.md](PROVENANCE.md) for the specimen's origin and the unresolved redistribution-licence question. No licence has been applied to the prototype. This branch is for review and does not change the Hellfire Motorsport theme.

The build uses FontTools and Skia PathOps; the lowercase tracing utility also uses Pillow. Its current script assumes the workspace's local PathOps dependency location and is not yet a portable release build.
