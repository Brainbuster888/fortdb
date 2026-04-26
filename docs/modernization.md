# Modernization Roadmap

This fork starts by making the original project testable and inspectable before
changing the storage format or public APIs.

## Compatibility Baseline

- Keep `fortdb.f` as the reference implementation for the binary format.
- Use Python regression tests to cover integer, real, string, scalar, array,
  removal, metadata, validation, and export workflows.
- Use CI to compile a Fortran smoke program with `gfortran` and verify that
  Python can read the generated file.

## Python Interface

- Package the Python reader/writer with `pyproject.toml`.
- Keep the original `File` API and operator shortcuts.
- Add structured metadata through `DatasetInfo`.
- Add `fortdb` CLI commands for listing, inspecting, validating, extracting,
  and converting files.

## Future Improvements

- Add endian-aware parsing and a versioned format marker if a v2 format is
  introduced.
- Add richer GUI browsing backed by the Python metadata API.
- Add optional exporters for HDF5 or Apache Arrow once the compatibility suite
  is stable.
