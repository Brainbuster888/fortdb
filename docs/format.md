# FortDB Binary Format

FortDB stores a sequence of named datasets in a Fortran stream unformatted file.
All integer metadata fields are four-byte integers written by the producing
compiler. Current readers assume little-endian host-native values.

## File Layout

| Offset | Size | Field |
| --- | ---: | --- |
| 0 | 4 | Number of datasets as `integer(kind=4)` |
| 4 | variable | Dataset records |

Each dataset record is stored sequentially:

| Field | Size | Description |
| --- | ---: | --- |
| Dataset name | 32 bytes | ASCII name, space padded by Fortran |
| Description | 40 bytes | Ten `integer(kind=4)` metadata fields |
| Payload | variable | Raw dataset values |

## Dataset Description

The ten description integers have this meaning:

| Index | Meaning |
| ---: | --- |
| 1 | Type id: `1` i4, `2` r4, `3` i8, `4` r8, `5` character, `6` logical i4 |
| 2 | Character element length for type id `5`; otherwise `0` |
| 3 | Number of dimensions, from scalar `0` through `7` |
| 4-10 | Dimension extents in Fortran order, padded with zeroes |

Dataset names are limited to 32 bytes. Leading and trailing spaces are ignored
by the public APIs, while spaces inside a name are significant.

## Compatibility Notes

- Existing files should remain readable before any format changes are made.
- Arrays are stored in Fortran ordering.
- Character datasets are fixed-width ASCII strings.
- Logical values are encoded as four-byte integer slots.
- The Python implementation currently prioritizes compatibility with files
  produced by the Fortran module in `fortdb.f`.
