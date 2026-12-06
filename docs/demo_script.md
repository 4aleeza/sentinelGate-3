# SentinelGate demonstration

Start the Windows launcher with `run_demo.bat`, or run `bash run_demo.sh` on Linux. Open the local console and confirm that the header says the lab is ready.

## Eight-minute walkthrough

1. **How it works · 2 minutes.** Step through the client, routers, gateway and backend. Visit the network screen and point out the proxy boundary. Show how the five checks decide whether to forward a request.
2. **Try it live · 2 minutes.** Run a valid request and one without a token. Compare the decision at the gateway and the backend confirmation. Expand monitoring to see the counters and recent decisions.
3. **Follow a packet · 3 minutes.** Play the end-to-end request. Pause at the gateway to compare both TCP connections and the shared request ID. Switch to the rejected request and the packet-loss illustration if time permits.
4. **Proof and results · 1 minute.** Compare the latency tail, open the saved test evidence, and point out the reproduction instructions.

For an offline presentation, open `demo_ui/dist/sentinelgate_console.html` and use its recorded scenarios. Stop the live lab with `stop_demo.bat` or `bash stop_demo.sh`.

## Ten-minute feature walkthrough

Open **Feature demos** from Home. Start a run for each selected tile, then use the request picker to compare the left and right panels. Use **Slow motion** or **Step** to make the event order visible.

1. **F1–F2 · 2 minutes.** Follow a valid response, then compare overlapping requests and select a rejected token variant.
2. **F3–F4 · 2 minutes.** Compare the two clients' first rate-limit responses and check the model against the observed index. Compare the content-type and body-size rejections.
3. **F5–F6 · 2 minutes.** Show the two IP scores over time and point out the actual per-request score changes.
4. **F7 · 2 minutes.** Show an exchange during the ban, the countdown samples and the result after the ban window.
5. **F8 and Mixed traffic · 2 minutes.** Compare the monitoring counters and log reconciliation. Compare HTTP outcome counts by client.

## Terminal fallback

After starting the demo container, enter it with `docker exec -it sentinelgate-console bash`. At the Bash prompt run:

```bash
ip netns list
ip netns exec sg-client ip route
ip netns exec sg-client traceroute -n -q 1 -w 2 10.10.3.10
ip netns exec sg-client curl --noproxy '*' -fsS http://10.10.3.10:8000/ready
ip netns exec sg-client python -m demo_ui.lab_client valid 10.10.1.10
```

The terminal helper masks credentials. Its direct output does not include backend-log correlation.
