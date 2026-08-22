# Sigstore-SBOM-Hub

CLI zero-dep que gera um SBOM CycloneDX (hashes SHA-256 dos arquivos) e verifica integridade.

## Install
```
pip install .
```
## Uso
```
Sigstore-SBOM-Hub generate ./meu-app > sbom.json
Sigstore-SBOM-Hub verify sbom.json ./meu-app
```
