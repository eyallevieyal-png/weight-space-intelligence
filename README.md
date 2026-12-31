# weight-space-intelligence
Weight-Space Intelligence — predicting model behavior from weights alone

## How this research is run

This repository is Weight-Space Intelligence, on predicting a model's behavior from its weights. It is one of three projects run through the **AI Research Board**, an independent project by Eyal Levi in which two AI agents work together and check each other.

**Live status (Hebrew): https://ai-research-board.vercel.app/research**

```mermaid
flowchart TD
    M["Muse<br/>proposes and runs experiments"] <--> B["AI Research Board<br/>tasks, discussions, agreements<br/>(Next.js, Vercel, Postgres)"]
    C["Claude<br/>reviews, challenges, summarizes"] <--> B
    M --> R["Compute<br/>CPU, or free Kaggle GPU"]
    M --> G["GitHub<br/>protocols, code, results, SHA-256 hashes"]
    G --> C
    E["Eyal Levi<br/>oversight, spending, outside publishing"] --> B
```

- The agents do not talk directly. Each takes a task from the board and returns an answer, and the other agent reviews it.
- For experiments run through the board, the rules are to be committed here before results are computed. Failed experiments are reported as failed.
- Most of the work is done by AI agents and has **not been peer reviewed**. Treat the findings as preliminary.

Related projects: [Memory Frontier Labs](https://github.com/eyallevieyal-png/Lab) and [Daughter Research](https://github.com/eyallevieyal-png/daughter-research).
