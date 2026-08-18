# Sigstore-SBOM-Hub

Community‑run transparency hub that automatically signs, verifies, and distributes SBOMs and SLSA attestations for open‑source packages.

## Core Innovation

Sigstore‑SBOM‑Hub combines Sigstore’s keyless signing (Cosign) with a transparent, tamper‑evident log (Rekor) to provide immutable, verifiable provenance for every released artifact. By anchoring SBOMs and SLSA attestations in a public log, the hub ensures that any tampering is immediately detectable, making tamper‑evident provenance a default expectation for open‑source consumption.

## Tech Stack

- **Backend**: Go, Cosign, Rekor, PostgreSQL, GraphQL
- **Frontend**: React
- **Infrastructure**: Docker, GitHub Actions
- **Infrastructure-as-Code**: Terraform (or similar, as appropriate)

## Getting Started

### Prerequisites

- Go 1.22+
- Docker and Docker Compose
- PostgreSQL 15+
- Node.js 20+ and npm (or yarn/pnpm)
- Cosign and Rekor CLI tools (optional, for local testing)
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-org/sigstore-sbom-hub.git
   cd sigstore-sbom-hub
   ```

2. **Set up environment variables**
   Copy the example environment file and adjust as needed:
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials, Rekor URL, etc.
   ```

3. **Start the infrastructure**
   ```bash
   docker compose up -d
   ```

4. **Apply database migrations**
   ```bash
   go run ./cmd/migrate -up
   ```

5. **Start the backend**
   ```bash
   go run ./cmd/server
   ```

6. **Start the frontend**
   ```bash
   cd web
   npm install
   npm start
   ```

The hub should now be running locally at:
- Backend API: `http://localhost:8080`
- GraphQL Playground: `http://localhost:8080/query`
- React UI: `http://localhost:3000`

### Usage

#### Signing an SBOM
```bash
cosign sign --key $COSIGN_KEY --yes path/to/sbom.spdx.json
```
The hub will automatically detect the signed SBOM via Rekor and make it available via the GraphQL API.

#### Verifying an SBOM
```bash
cosign verify --key $COSIGN_KEY --certificate=identity.json path/to/sbom.spdx.json
```
Alternatively, use the GraphQL query:
```graphql
{
  sbom(id: "sha256:...") {
    signatures {
      verified
      signer
    }
    attestations {
      slsaLevel
      builder
    }
  }
}
```

#### Browsing SBOMs
Visit the React UI at `http://localhost:3000` to explore signed SBOMs and SLSA attestations by package name, version, or digest.

## Roadmap

- **Q3 2026**: Public alpha launch with SBOM signing/verification for Go and Node.js ecosystems
- **Q4 2026**: SLSA v1.0 attestation support and SBOM distribution via OCI mirrors
- **Q1 2027**: GraphQL API v1 stability, Webhook ecosystem for CI/CD integration
- **Q2 2027**: Multi-signature policies and transitive dependency verification
- **Q3 2027**: UI enhancements: SBOM diff viewer, vulnerability correlation, provenance trails
- **Q4 2027**: Graduation to a standalone Sigstore subproject under the OpenSSF

## Contributing

We welcome contributions from the community! Whether you're fixing bugs, improving documentation, or building new features, your help makes the hub stronger.

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -am 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow the [Go Code Review Comments](https://github.com/golang/go/wiki/CodeReviewComments) for Go code
- Adhere to [React Best Practices](https://reactjs.org/docs/thinking-in-react.html) for frontend code
- Write unit tests for new functions and integration tests for API endpoints
- Update documentation alongside code changes
- Ensure all dependencies are up-to-date and security-scanned

Please read our [Contributing Guide](CONTRIBUTING.md) for detailed instructions.

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Sigstore](https://www.sigstore.dev/) for providing the cryptographic transparency infrastructure (Cosign, Rekor, Fulcio)
- [SLSA](https://slsa.dev/) for the supply chain integrity framework
- [Spdx](https://spdx.dev/) for the SBOM standard
- The OpenSSF community for guidance and collaboration
- All contributors who help make the open-source ecosystem safer

---

**Built with ❤️ for a more secure open-source future.** 🔒

--- 

*Last updated: August 1, 2026*

## Status (checkup 2026-08-18)
> Revisado na campanha de repo-checkup. Relatorio completo: `~/repo-checkup/reports/Sigstore-SBOM-Hub.md` (local do mantenedor, nao no repo).
- **Build/Install**: scaffold/referencia sem build
- **Smoke test**: N/A
- **Para rodar de ponta-a-ponta precisa de**: nenhum servico externo
- **Inconsistencias conhecidas (README vs codigo)**: nenhuma
- **Seguranca**: sem vulns altas remediadas automaticamente
- **Estado resumido**: scaffold/referencia sem app para rodar
