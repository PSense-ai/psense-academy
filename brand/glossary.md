# PSense Academy glossary

**Seed list, 14 November 2026.** Owner: Nikhil (Phase 0 task 0.3).

One word for each thing, used the same way in every lesson. The rule is: **use the word the app shows**. Each entry below was taken from the role guides that ship with PSense SCD; check each one on screen in 1.2.84 before a second lesson uses it, then change its status to **checked**.

| Term (as on screen) | Plain meaning | Do not say | Status |
|---|---|---|---|
| **PSense SCD** | the desktop app. Full name: Synapse Capsule Designer | "capsule" for anything a learner creates; "PSense Studio" (only the Welcome page says it) | seed |
| **Project** | a folder with `src/config.json` and its flows; Explorer lists them under *Projects* | "capsule", "workspace" | seed |
| **Process** | how a running project is named in tickets and Ask the Org (`process_id`) | — | seed |
| **Flow** | one path of nodes, from start marker to end marker | "pipeline" for a single flow | seed |
| **Node** | one step in a flow | "block", "component" | seed |
| **Container** | a node that holds other nodes: Try Catch, For Each, Gate, OR Gate, While | — | seed |
| **Listener** | the node that starts a flow when something arrives (HTTP, schedule, email, file, queue) | "trigger" alone | seed |
| **Transformer** | the node that changes a message's shape, by mapping or script | — | seed |
| **Launch (all flows)** | the Run dialog button that starts every flow in a project | — | seed |
| **Run configuration** | a saved set of flows and environment variables for launching | — | seed |
| **Simulate / Suggest input / Fire** | Debug tab tools to send a test message to a running flow | — | seed |
| **Replay** | re-run a captured message in quarantine: outbound steps only acknowledge | — | seed |
| **Replay live** | re-run a captured message for real, after a confirmation | — | seed |
| **Dead-letter queue (DLQ)** | where messages that still fail are parked | — | seed |
| **Error code** | the code on every runtime error, with the failed node and a fix hint | — | seed |
| **Servers tab** | where the local services are started, stopped and their logs read. It names them *Config API*, *AI flow builder*, *AI hub service* and *Workflow API* | "SLM", "PCF" on screen | seed |
| **Server Logs** | the bottom-panel tab with the running flows' output (the shipped guides call it "Terminal") | "Terminal" | seed |
| **Shell** | a terminal tab opened in the project folder | — | seed |
| **Conversation layout / classic layout** | the default layout, with the assistant docked on the right; View ▸ *Use classic layout* switches back | — | seed |
| **Assistant** | the right-hand AI column, with the scopes *Flow*, *App* and *DevOps* (also called the AI panel in the guides) | — | to settle |
| **Start from a Template** | the Welcome-page entry to the 10 sample flows that ship with the app | "sample gallery" | seed |
| **Sandbox as** | the persona switch in My Tasks (Requester, Manager, Ops), shown in the local `demo` org | — | seed |
| **Workflow API** | the service behind tickets, My Tasks, approvals and SLAs; started from the Servers tab | — | seed |
| **Ticket** | a piece of human work a flow creates | "case" | seed |
| **Ticket type / ticket label** | the identifier (`CLIENT_SIGNOFF`) and the name people use (*Client signoff*) | — | seed |
| **My Tasks** | the list of tickets for you: *To act* and *Claimable* | "inbox" | seed |
| **Claim / Approve / Reject / Resolve / Escalate** | ticket actions. Resolve is **not** an approval | — | seed |
| **Persona** | who you act as in the app's sandbox (Requester, Manager, Ops) | — | seed |
| **SLA** | the deadline on a ticket | — | seed |
| **Maker-checker** | the rule that one role raises and another approves | "four-eyes" (use it only to explain once) | seed |
| **AI panel** | the panel that builds flows from a description (Build, Chat, Edit) | — | seed |
| **Plan / cards** | the AI panel's proposed steps, and the questions it asks per node | — | seed |
| **Cortex Studio** | the surface for org knowledge and Ask the Org | — | seed |
| **Ask the Org** | asking about, and acting on, a process in plain language | — | seed |
| **Smart / Knowledge / API / Auto** | Ask the Org modes | — | seed |

## To settle (from the route file, section 12.2)

| Conflict | Options | Decision |
|---|---|---|
| Product names (Synapse, Cortex Companion, Integ, Pipelines, Intelligent Workflows, Cerebra) | must come from psense-web `TRUTH.md` §2.1 | waiting for psense-web |
| "Connection" | a link between nodes on the canvas (footer says *Connections: n*) **and** a named external service (Settings ▸ Connections) | — |
| "Cortex Companion" vs "AI panel" / "Cortex Studio" | product name vs on-screen names | — |
| "AMC" | the control plane in code; Annual Maintenance Contract in CRM work | avoid "AMC" on screen; say Cerebra once confirmed |

## Meridian Logistics cast (fictional)

| Name | Role |
|---|---|
| Priya | integration developer; the learner follows Priya's work |
| Marcus | operations manager; approves high-value shipments |
| Aisha | finance analyst; invoices and claims |
| Leo | QA engineer |
| Sam | IT operations |
| Kestrel Foods, Brightpath Retail, Northgate Pharma | customers (data only) |
| Skyway Express (REST), Coastline Freight (SOAP) | carriers (mock services) |
