# Report outline

Suggested budget: 8 pages. Use the course range of 6–10 pages in `ROADMAP.md`. Rewrite from the [evidence draft](report_evidence_sections.md).

| Section | Pages | Material |
| --- | ---: | --- |
| Problem, scope and report map | 0.5 | Student framing against `ROADMAP.md` |
| Architecture, IPv4 addressing and routes | 1 | `docs/diagrams/topology.svg`; addressing and forwarding table from `docs/facts_sheet.md` |
| Routing observations and two TCP connections | 1.5 | P-01 TTL ladder and endpoints; four annotated views; `evidence/captures/stage5/20261123T040252Z/verification.csv` |
| Security controls and observability | 1 | Short threshold table; allowed/rejected outcome and counter excerpts from `docs/facts_sheet.md` |
| Packet evidence for rejection and unreachability | 1 | P-03 and P-09 views; `docs/packet_evidence.md`, `evidence/captures/stage5/MANIFEST.csv` |
| Experiment method and results | 1.5 | Workload table, three observed-loss columns, condensed case matrix; `docs/report_evidence_sections.md`, `results/per_run.csv` |
| Student discussion, limitations and next steps | 1 | Prompts below; base comparisons on `docs/facts_sheet.md` |
| Contributions, AI use and evidence references | 0.5 | Student text and completed `docs/ai_use_disclosure.md` |

## Screenshot assignments

| Capture | Student annotation target | Source |
| --- | --- | --- |
| P-01 P1, P2, P3, P4 | Show matched request ID, TTL, endpoints, ports and TCP flags; identify the separate upstream connection at P4 | `evidence/captures/stage5/20261123T040252Z/P-01/`; `docs/facts_sheet.md` |
| P-03 client side and P4 | Show rejected HTTP exchange and the final run's zero-packet backend capture under its recorded filter | `evidence/captures/stage5/20261123T040252Z/P-03/`; `evidence/captures/stage5/MANIFEST.csv` |
| P-09 P1 | Annotate unreachable message, router source, and quoted original destination | `evidence/captures/stage5/20261123T040252Z/P-09/P1_summary.csv` |

Mask Authorization in screenshots and keep the original captures private. See `docs/packet_evidence.md`.

## Student writing prompts

- What does the TTL ladder show at each observation point? How do the socket tuples and request ID support the proxy-boundary explanation?
- Which outcomes stayed the same across loss conditions? What changed in latency, retransmissions and paced goodput?
- What does each observed-loss estimator count? Where do the saved data stop supporting explanation?
- Which factors limit generalization: pacing, veth and shared host, one-way Bernoulli loss, offload visibility, sample count, unseeded netem, in-memory state?
- What would you test or change next, and which observation motivates it?
- What did you personally write, change and verify? Use your own records and instructor-confirmed contribution statement.
