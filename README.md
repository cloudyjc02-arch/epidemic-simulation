# Epidemic Simulation — Agent-Based Model

A grid-based epidemic simulation built with Python and Mesa.
Agents move around a 2D grid and can infect each other, recover, or die.

---

## Files

| File | Purpose |
|---|---|
| `model.py` | Core simulation logic (agents, states, grid) |
| `run.py` | Live visual simulation with grid + chart |
| `batch_run.py` | Batch experiments varying infection rate |

---

## Setup

### 1. Make sure you have Python installed
Open CMD and type:
python --version
You should see Python 3.8 or higher.

### 2. Install required libraries
pip install mesa matplotlib numpy

### 3. Navigate to the project folder
cd C:\Users\user\epidemic_simulation

---

## How to Run

### Live visual simulation
python run.py
- A window opens with the agent grid on the left and a live chart on the right
- Click **Step** to advance one step at a time
- Click **▶ Run** to animate automatically
- Click **■ Stop** to pause

### Batch experiments
python batch_run.py
- Runs the simulation 5 times each at 5 different infection rates
- Saves a chart of results as `batch_results.png`

---

## Agent States

| Colour | State | Meaning |
|---|---|---|
| 🟢 Green | Susceptible | Healthy, can be infected |
| 🔴 Red | Infected | Sick, moving and spreading disease |
| 🔵 Blue | Recovered | Immune, no longer infectious |
| ⚫ Black | Dead | Removed from simulation |

---

## Parameters (edit at top of each file)

| Parameter | Default | Meaning |
|---|---|---|
| `N_AGENTS` | 200 | Total number of people |
| `INFECTION_RATE` | 0.3 | Chance of spreading per contact |
| `RECOVERY_TIME` | 14 | Steps until recovery/death |
| `MORTALITY_RATE` | 0.02 | Chance of dying when recovery time is reached |
| `INITIAL_INFECTED` | 5 | Number of infected agents at start |