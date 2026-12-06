# Topology and capture points

Sources: `docs/architecture.md`, `evidence/routing/topology-20261121T214546Z-719653384.txt`, `evidence/routing/stage5/20261123T040252Z.txt`, `evidence/captures/stage5/MANIFEST.csv`, and `evidence/experiments/stage6-fast/run-04-baseline/config.json`. Stage 6 P2 placement is recorded in `evidence/experiments/stage6-fast/run-04-baseline/P2.txt`.

```mermaid
flowchart LR
 C["sg-client · P1 sg-c0"] ---|"10.10.1.0/24 • sg-c0 10.10.1.10 ↔ sg-r10 10.10.1.1"| R1["sg-r1 · Stage 5 P2 sg-r11"]
 R1 ---|"10.10.2.0/24 • sg-r11 10.10.2.1 ↔ sg-r20 10.10.2.2 • netem → R2"| R2["sg-r2 · Stage 6 P2 sg-r20"]
 R2 ---|"10.10.3.0/24 • sg-r21 10.10.3.1 ↔ sg-g0 10.10.3.10"| G["sg-gateway · P3 sg-g0 · P4 sg-g1 · proxy boundary"]
 G ---|"10.10.4.0/24 • sg-g1 10.10.4.1 ↔ sg-b0 10.10.4.10"| B["sg-backend"]
 C -. "Client TCP to :8000" .-> G
 G -. "Separate upstream TCP to :9000" .-> B
```

```text
sg-client       sg-r1                sg-r2                sg-gateway             sg-backend
sg-c0 (P1) ─── sg-r10   sg-r11 ──── sg-r20   sg-r21 ──── sg-g0 (P3) sg-g1 (P4) ─ sg-b0
10.10.1.10     10.10.1.1 10.10.2.1   10.10.2.2 10.10.3.1   10.10.3.10  10.10.4.1    10.10.4.10
10.10.1.0/24            10.10.2.0/24          10.10.3.0/24             10.10.4.0/24
                        P2 (Stage 5) P2 (Stage 6)
                        netem ────→
client TCP ────────────────────────────────────────────→ :8000 │ separate upstream TCP → :9000
                                                                │ application proxy boundary
```

[SVG](topology.svg)

[PNG](topology.png) rendered locally from the SVG.
