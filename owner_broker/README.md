# Native MellowOwnerBroker

## Owner feedback consent workflow

After an authorized installation, the genuine Windows owner can open MellowOwnerControl and select Feedback consent (owner only), or launch it with --feedback. The same existing elevated owner control pipe verifies the configured Windows owner SID, administrator role and integrity. A trusted pre-existing Windows remote desktop session may be used; this does not expose a new network listener. Do not expose RDP directly to the internet.
The dialog requires exact chat ID, conversation URL and independently verified connector fingerprint, and displays the requested scope and duration for explicit confirmation. Read current consent before granting/revoking. A stale revision or inconsistent receipt fails closed; read current state before any new operation. No dispatch or execution permission is granted by the dialog alone. Trusted connector identity presentation and live installation/acceptance remain pending.


## Stage 4.1 development source

The existing elevated owner control path now supports a separate status-only feedback consent record. It records an exact chat/URL and connector fingerprint with revision checking, expiry from 60 seconds to 30 days, and revocation. The executor data path exposes none of these owner controls. Existing development tier and elevated-operation allowlist remain unchanged. Consent readback explicitly is not dispatch authorization.
The source-only record is not a complete user workflow: independent owner enrollment and UI, trusted identity binding, live readback and restart acceptance, and owner-authorized installation remain outstanding. Do not substitute caller-provided fingerprints or connector credentials for owner verification.


This directory contains the original native C# source and Windows build inputs, imported without changing the broker authorization or service behavior.

Build on Windows x64 with `powershell -NoProfile -File owner_broker/build.ps1` from the repository root. The build produces three executables under `owner_broker/bin` and local receipts; these generated files are not tracked. Compilation is not installation or owner authorization.

The existing protected installer in `installer/windows` still requires an owner-approved bundle or signed MSI and genuine Windows administrative approval. This import does not change those requirements. Never commit private binaries, keys, policy state, logs or installation receipts.

The original candidate executables matched the installed executables by SHA-256 on 2026-12-06; the source-to-binary build provenance and clean-system installation are separate checks.

Build an installer-compatible local bundle using: powershell -NoProfile -File owner_broker/build-bundle.ps1 -OutputDirectory payload. The automatic Windows installer uses this builder if no explicit broker package or MSI is provided and no broker bundle already exists. All existing protected installer checks and owner consent remain required.
