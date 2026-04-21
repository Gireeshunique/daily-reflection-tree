# 🌳 Daily Reflection Tree Diagram

```mermaid
flowchart TD

START["Start: Reflection begins"] --> A1_Q1["How was your day?"]

%% Axis 1: Locus of Control
A1_Q1 --> A1_D1{"Day Type"}
A1_D1 -->|Productive / Mixed| A1_HIGH["What made it go well?"]
A1_D1 -->|Tough / Frustrating| A1_LOW["Reaction to problems?"]

A1_HIGH --> A1_R1["Reflection: You showed agency"]
A1_LOW --> A1_R2["Reflection: Notice your choices"]

%% Bridge to Axis 2
A1_R1 --> B1["Shift to contribution"]
A1_R2 --> B1

%% Axis 2: Contribution vs Entitlement
B1 --> A2_Q1["What did you do today?"]
A2_Q1 --> A2_D1{"Behavior Type"}

A2_D1 -->|Helped / Extra effort| A2_CONTRIB["Why did you contribute?"]
A2_D1 -->|Expected / Frustrated| A2_ENT["What felt missing?"]

A2_CONTRIB --> A2_R1["Reflection: Contribution builds value"]
A2_ENT --> A2_R2["Reflection: Shift toward contribution"]

%% Bridge to Axis 3
A2_R1 --> B2["Expand your perspective"]
A2_R2 --> B2

%% Axis 3: Radius of Concern
B2 --> A3_Q1["Who was impacted?"]
A3_Q1 --> A3_D1{"Impact Scope"}

A3_D1 -->|Just me| A3_SELF["Self-focused"]
A3_D1 -->|Team / Colleague| A3_TEAM["Team-aware"]
A3_D1 -->|Customer| A3_WIDE["Wide impact"]

A3_SELF --> A3_R1["Reflection: Expand beyond self"]
A3_TEAM --> A3_R2["Reflection: Balanced thinking"]
A3_WIDE --> A3_R3["Reflection: Meaning through impact"]

%% Summary
A3_R1 --> SUMMARY["Summary: Reflection across all axes"]
A3_R2 --> SUMMARY
A3_R3 --> SUMMARY

SUMMARY --> END["End Session"]
```
