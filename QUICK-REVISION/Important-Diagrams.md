# Important Diagrams (Mermaid/ASCII Notes)

## 1) Three-schema architecture
```mermaid
flowchart TB
    E1[External View 1]
    E2[External View 2]
    C[Conceptual Schema]
    I[Internal Schema]
    DB[(Stored Database)]
    E1 --> C
    E2 --> C
    C --> I
    I --> DB
```

## 2) Transaction states
```mermaid
stateDiagram-v2
    direction LR
    [*] --> Active
    Active --> PartiallyCommitted
    Active --> Failed
    PartiallyCommitted --> Committed
    PartiallyCommitted --> Failed
    Failed --> Aborted
    Aborted --> [*]
    Committed --> [*]
```

## 3) Precedence graph example (acyclic)
```mermaid
flowchart LR
    T1[T1] --> T2[T2]
```

Use these as templates; redraw labels to match exam questions.