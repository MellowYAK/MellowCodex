# Native MellowOwnerBroker

This directory contains the original native C# source and Windows build inputs, imported without changing the broker authorization or service behavior.

Build on Windows x64 with `powershell -NoProfile -File owner_broker/build.ps1` from the repository root. The build produces three executables under `owner_broker/bin` and local receipts; these generated files are not tracked. Compilation is not installation or owner authorization.

The existing protected installer in `installer/windows` still requires an owner-approved bundle or signed MSI and genuine Windows administrative approval. This import does not change those requirements. Never commit private binaries, keys, policy state, logs or installation receipts.

The original candidate executables matched the installed executables by SHA-256 on 2026-12-06; the source-to-binary build provenance and clean-system installation are separate checks.

Build an installer-compatible local bundle using: powershell -NoProfile -File owner_broker/build-bundle.ps1 -OutputDirectory payload. The automatic Windows installer uses this builder if no explicit broker package or MSI is provided and no broker bundle already exists. All existing protected installer checks and owner consent remain required.
