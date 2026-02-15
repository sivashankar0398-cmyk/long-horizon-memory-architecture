# Long-Horizon Memory Architecture for LLM Agents

## Overview

This project explores a key failure mode in long-horizon LLM agents: **drift**.

Most agents rely on transcript replay — appending every interaction to the prompt at each turn. As conversations grow longer:

- Context grows linearly  
- Token usage increases significantly  
- Early constraints lose salience  
- Stability degrades once the context window saturates  

Motivated by the paper *"Memory Control for Long-Horizon Agents"*  
(Fouad Bousetouane, University of Chicago)  
https://arxiv.org/abs/2601.11653  

I implemented a simplified architectural probe comparing:

1. Transcript Replay (Baseline)
2. Structured Bounded Memory (ACC-lite)

---

## Architecture Comparison

### Transcript Replay (Baseline)

- Replays full conversation history each turn
- Context grows continuously
- Early turns eventually truncated when context window saturates

### Structured Memory (ACC-lite)

Instead of replaying the raw transcript, the agent maintains a bounded structured state:

- Goal  
- Active Constraints  
- Current Plan  

This state is incrementally updated and used as the primary context for generation.

---

## Experimental Setup

- 25-turn constraint accumulation stress test
- Evaluated:
  - Constraint retention
  - Violations
  - Prompt token growth

Model used: Qwen2.5-1.5B-Instruct (via HuggingFace)

---

## Results

### Transcript Replay (Baseline)

- Final Constraint Retention: **33%**
- Total Tokens Used: **44,747**
- Early turns truncated once context window saturated

### Structured Memory (ACC-lite)

- Final Constraint Retention: **67%**
- Total Tokens Used: **1,100** (~40× reduction)
- Memory footprint remained bounded

---

## Memory Growth

![Memory Growth](results/memory_growth.png)

Transcript replay quickly saturates the context window, while structured memory remains bounded.

---

## Constraint Retention

![Retention Plot](results/retention_plot.png)

Under long-horizon stress, structured memory retained more active constraints than transcript replay.

---

## Key Takeaways

- Long-horizon instability is partly a **memory architecture problem**
- Transcript replay does not scale well with interaction length
- Structured bounded memory dramatically reduces token cost
- Architectural memory design impacts constraint retention behavior

---

## Limitations

- This is a simplified ACC-inspired implementation (not a full reproduction)
- Rule-based evaluation was used for constraint validation
- Results are based on a single-model small-scale stress test
- No statistical multi-run averaging included

---

## Repository Structure

