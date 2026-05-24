# Project Rationale

## What is this project?

This project is an Agent-Based Model (ABM) of an epidemic spreading through a
population. It simulates individual people moving around a grid, coming into
contact with each other, and potentially transmitting a disease. Each person
is modelled as an independent agent with their own state and behaviour.

---

## Why Agent-Based Modelling?

Traditional epidemic models (like the classic SIR model) treat the population
as a single group and use equations to describe how it changes over time. They
are useful but they assume everyone behaves the same way and mixes randomly.

Agent-Based Models are different. Instead of equations, we simulate each
person individually. This lets us capture:

- **Spatial effects** — disease spreads locally, not randomly across the whole
  population at once
- **Randomness** — not every contact leads to infection; outcomes vary each run
- **Emergent behaviour** — complex epidemic curves arise from simple individual
  rules, not from being programmed in directly

ABMs are widely used in epidemiology research, including during COVID-19, to
study how interventions like social distancing affect disease spread.

---

## How the model works

### States
Every agent is always in one of four states:

- **Susceptible** — healthy and can catch the disease
- **Infected** — sick, moving around, and able to infect neighbours
- **Recovered** — no longer sick or infectious
- **Dead** — removed from the simulation

### Each step (one unit of time)
1. All agents are activated in a random order
2. Susceptible and Infected agents move to a random neighbouring cell
3. Infected agents attempt to infect each susceptible neighbour
4. If an infected agent has been sick for `recovery_time` steps, they either
   recover (probability: `1 - mortality_rate`) or die (probability:
   `mortality_rate`)

### Key parameters
- `infection_rate` — controls how contagious the disease is
- `recovery_time` — controls how long the infectious period lasts
- `mortality_rate` — controls how deadly the disease is

---

## What the experiments show

The batch experiment in `batch_run.py` varies the infection rate from 0.1 to
0.5 and measures outcomes across multiple runs. The results demonstrate:

- Higher infection rates lead to larger and faster outbreaks
- Peak infected count rises sharply with infection rate
- Total deaths increase with infection rate even when mortality rate is fixed,
  because more people get infected overall
- Epidemics end faster at very high infection rates because the susceptible
  population is exhausted quickly

---

## Limitations

- Agents move completely randomly — real people have structured movement
  patterns (home, work, shops)
- There is no reinfection — recovered agents are permanently immune
- The grid is a simplified 2D world — real contact networks are more complex
- All agents are identical — real populations vary in age, health, and
  behaviour

These are reasonable simplifications for a foundational model and could be
extended in future work.

---

## Tools used

| Tool | Purpose |
|---|---|
| Python 3 | Programming language |
| Mesa | Agent-based modelling framework |
| Matplotlib | Visualisation and charting |
| NumPy | Numerical averaging for batch results |