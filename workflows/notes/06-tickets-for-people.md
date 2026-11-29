# 6 · Tickets for a person (Task node)

When a workflow cannot finish on its own, it raises a review ticket. Nothing is lost, and a person decides.

## How it is built

A mapping lays out the ticket, then the Task node raises it:

```json
{"target": "ticket_type", "const": "EXPENSE_AUDIT"},
{"target": "ticket_name", "compute": {"op": "expr", "expr": "'Receipt ' + str(record.get('file_name')) + ': ' + record['problems'][0]"}},
{"target": "status", "const": "PENDING"},
{"target": "priority", "const": 4},
{"target": "domain_payload", "compute": {"op": "merge", "args": ["$"]}}
```

The Task node (`TaskNode`, operation `CREATE_TICKET`) sends it to the **Workflow API**.
- The reply carries `ticket_id`, and `ticket.domain_payload` (what you sent).
- The step after it reads both.

## Priority

PSense reads a **higher number as more urgent**:

| Priority | Shows as |
|---|---|
| 1 | Low |
| 4 | Medium |
| 7 | High |
| 9 | Critical |

In these workflows:
- **Critical:** a failed shipping label, stock that changed before it could be taken.
- **Medium:** an order on hold, a receipt that needs an audit.
- **Urgent:** the digest counts tickets at priority 7 or higher as urgent.

## Where to see them

PSense SCD ▸ **Tools ▸ Workflow**. Click a ticket to see its priority and details. The details are the `domain_payload`, so put the numbers a person needs in it. The receipt ticket carries the database's own sums.

## Things to know

- **Start the Workflow API first** (Servers tab). Without it, the ticket step fails. The receipt workflow then saves the receipt as `audit_ticket_failed`, kept out of the books.
- **Tickets are stored by the Workflow API**, under the project's id (`registered_process_id`, here `ops_automations_v1`). Count them by that id, as the digest does, or you also count other projects' tickets.
