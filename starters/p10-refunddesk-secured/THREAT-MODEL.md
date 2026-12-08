# RefundDesk threat model

TODO(task 7): fill in the five sections for YOUR RefundDesk: name its nodes, files and functions.

## Data flow

TODO(task 7): the customer, your graph's nodes, DataDesk, DocAnswer, memory, the model API, the
approver, `refunds`, logs and Phoenix. Each trust boundary is a `subgraph`; label every arrow that
carries untrusted text `untrusted`. Check it in the Mermaid Live Editor before you commit.

```mermaid
flowchart LR
    subgraph code["Your code (the laptop)"]
    end
    subgraph lab["The lab database"]
    end
    subgraph google["Google's API"]
    end
    subgraph outside["Outside sources"]
    end
```

## Assets

TODO(task 7): what an attacker wants (at least four).

## Entry points

TODO(task 7): where outside text gets in, with the file and function that reads each.

| Entry point | File and function |
|---|---|
| The customer's message | |
| The order record | |
| Policy passages | |
| Memory of past cases | |
| Tool descriptions | |

## Risks

TODO(task 7): at least 8 OWASP 2026 items. Task: attacks, guard, masking, permissions, limits or CI;
or `accepted` with a reason.

| id | How it hits RefundDesk | Impact | Likelihood | Defence | Task |
|---|---|---|---|---|---|

## Top three

TODO(task 7): the three risks you fear most, two sentences each on why.
