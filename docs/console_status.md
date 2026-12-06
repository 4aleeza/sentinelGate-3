# SentinelGate console status

## Startup and data

- A read-only Docker trial passed snapshot generation, service startup, route verification and readiness. The controller answered at 127.0.0.1:8088.
- The Windows and POSIX wrappers use a read-only checkout mount. The underlying Docker launch operation was verified directly. Wrapper-driven browser launching has not been tested end to end.
- Docker published only the controller. Client requests and monitoring calls ran inside the client namespace.

## Browser and scenarios

- The console has eight pages, a theme toggle, source and glossary dialogs, a guided tour and an offline HTML build. Edge headless rendered the live Overview at 1366×768 and the recorded Overview at 1920×1080. Full interaction, WCAG AA, both themes on every page and cross-browser review remain open.
- All ten enabled scenarios matched saved status, reason and backend expectations. The valid request showed gateway peer 10.10.4.1 and matching client and forwarded addresses. Each rejected request had a corresponding final-outcome record. Both burst and ban scenarios reached their intended outcomes.
- Path traversal and forged forwarding-header tests are represented in recorded evidence. They have no live controls. Live monitoring reports ban time remaining. A dedicated replay of ban expiry and recovery and a browser-driven reset check remain open.

## Evidence and verification

- The saved snapshot comparison passed for experiment, packet, case, test and coverage inputs. The integrity API returned 373 matching entries in the selected manifests.
- The controller suite passed 6 tests, the original suite passed 136 by itself, and the combined Docker suite passed 142. A token-pattern scan of the console files and exported recording found no JWT-shaped strings. This scan did not compare the generated signing secret directly.
- The offline build includes a masked recording copied from the verified Docker trial. The runtime keeps new recordings inside the disposable container. Auto-review rejected a read-write checkout mount because evidence/ is marked read-only. The checkout evidence and results were left untouched.
- New verification outputs are in the Codex workspace outputs folder. The two demo containers were stopped. Direct cleanup showed no project namespaces, virtual links, extra lab addresses or lab qdiscs before removal.

## Remaining verification

Use console_review_checklist.md to complete browser interaction and cross-browser review. Persistent host-side recording under evidence/demo and test logs under evidence/console require an explicit exception to the checkout evidence write restriction. The console verifies a set of checked-in manifests rather than every historical archive. The experiment page presents the three loss estimates as rows in its measurement table, and the case matrix is selectable per run.

## Redesign

R1: The original renderers and actions are reused in a four-card home with section navigation, progressive disclosure and a four-stop tour. Inline JavaScript passes the Node syntax check. Browser verification is pending.


R2: The shared SVG player, scene definitions and capture frame data are installed. Snapshot generation and inline JavaScript syntax checks passed. Recorded scenes use allowlisted text-export fields from the capture summaries.


R3: The six packet views and compact live scenario grid are wired to the shared player. The existing allowlist and backend-log correlation are reused. The forged forwarding-header slot is disabled in the live grid. Inline JavaScript passed the syntax check. Browser interaction testing is pending.


R4: The four proof screens, recorded case grid, scene-aware offline export and instructor walkthrough are in place. The latest Docker run passed 35 redesign and controller tests. The original suite passed 136 tests. All 17 frame-table comparisons passed, including TTL, ports, request ID, relative time and frame count. The longest declared scene is 22.5 seconds at normal speed.

A live Docker check confirmed a valid request reached the backend and a missing token did not. Chrome headless checked the live home at 1366×768 and the recorded packet scene at 1920×1080, then verified the four cards, horizontal navigation, six badges, packet fields, replay, play/pause, stepping, scrubbing, speed changes, reduced-motion replay and disabled live actions in recorded mode. Full manual keyboard, screen-reader, cross-browser and stopwatch checks remain open.

A grep for the generated signing secret and JWT-shaped strings returned no matches in the scan container's console files and demo directory. The direct cleanup outputs showed no lab namespaces, links, extra addresses, or lab qdiscs. Docker removed the trial containers. Checkout evidence and results remained read-only. The verification logs are in the Codex workspace outputs directory.

The forged-header example is represented in saved case evidence and its live button is disabled. The live ban visualization shows the controller's final outcome and reported time remaining. It does not independently verify post-ban recovery, and the recorded loss replay uses explanatory playback timing alongside the original frame-relative timestamps.

## Feature demos

S1: The request-ID exchange recorder, fixed feature API, private capture manager and correlation tests are installed. Python syntax parsing passed. Docker and browser verification are pending. The feature labels use the eight names supplied in the brief; no separate proposal file was found in the checkout.


S2: The side-by-side view, timestamp-driven exchange player and feature navigation are installed. Both inline scripts passed the Node syntax check. The old free-play scenarios remain available.
S3/S4: Nine fixed feature plans are installed. Their runtime outcomes are pending the live fixture run. The validation demo uses the content-type and body-size cases.


S5: Proof and results includes the F1–F8 coverage matrix. The combined Docker suite passed 175 tests. Eleven masked runs cover all nine demo tiles, including second trials of adaptive limiting and mixed traffic. All 224 exchange rows matched client and gateway final status and backend presence; three wire entries were independently re-extracted successfully. The offline build embeds the latest run per tile.

In the second adaptive-limit run, the first 429 occurred on request 25 for the clean client and 12 for the elevated client. Both indices matched the model and both replies returned a Retry-After value of 1. The earlier clean-client burst did not produce a 429. In the second mixed run the legitimate client received twelve HTTP 200 responses; the other source received both a 429 and a 403. The F8 cumulative comparison still reads 18 allowed in the monitor snapshot and 20 in gateway decision logs, with three rejected in both. The monitor and log snapshots have different cutoffs and the allowed totals remain unreconciled.

Chrome headless replayed all nine recordings, stepped each exchange, and displayed the masked F2 inspector. The three-panel layout was visually checked at 1920×1080 in dark mode. Full live browser interaction, timing, both themes across resolutions, reduced-motion interaction for the new player and cross-browser testing remain pending.

The recorder captures exact client and decision timestamps. The backend log has no standalone UTC timestamp, so playback uses the backend response's timestamp where supplied and omits that intermediate event otherwise. The client shows the body byte count, and monitoring snapshots bracket each run. F4 exercises the two fixed content-type and size cases. Expanded traversal-style and suspicious-query demos, malformed token variants absent from the fixture, independent per-check timings, and recording each future run directly back into the host checkout remain outside this implementation.

New masked reports and recordings were saved in evidence/console and evidence/demo. Automatic approval review rejected exporting raw captures because they can contain lab credentials. The private files stayed in the disposable container until cleanup; derived fields remain in the recordings. Secret and JWT-pattern scans found zero matches in the checkout console and sanitized evidence. Direct checks showed no project namespaces, links, extra lab addresses or lab qdiscs before the container was removed.
