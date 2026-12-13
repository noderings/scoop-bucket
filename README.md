# NodeRings Scoop bucket

[![Update](https://github.com/noderings/scoop-bucket/actions/workflows/update.yml/badge.svg)](https://github.com/noderings/scoop-bucket/actions/workflows/update.yml)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](https://github.com/noderings/scoop-bucket/blob/main/LICENSE)

Scoop manifests for [NodeRings](https://noderings.com), a marketplace for VPS providers.

## nr

`nr` is the NodeRings provider CLI. It registers and manages the agent that connects a provider's hypervisor to the marketplace, while the hypervisor credential stays local.

```powershell
scoop bucket add noderings https://github.com/noderings/scoop-bucket
scoop install noderings/nr
nr version
```

The manifest installs the prebuilt Windows binary from the [noderings/cli releases](https://github.com/noderings/cli/releases) and checks the SHA-256 from the release's `checksums.txt`. A scheduled workflow moves it to the newest release, and `scoop update` picks it up.

## Links

- Website: [noderings.com](https://noderings.com)
- Docs: [docs.noderings.com](https://docs.noderings.com)
- CLI docs: [docs.noderings.com/docs/cli](https://docs.noderings.com/docs/cli)
- CLI source: [github.com/noderings/cli](https://github.com/noderings/cli)

## License

The manifests in this repository are under the Apache License 2.0, the same as the CLI.
