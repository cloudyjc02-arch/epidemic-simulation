import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
import numpy as np
from model import EpidemicModel, State

# ── Experiment parameters ────────────────────────────────────────────────────
INFECTION_RATES  = [0.1, 0.2, 0.3, 0.4, 0.5]   # values to test
RUNS_PER_RATE    = 5                              # runs averaged together
MAX_STEPS        = 200
N_AGENTS         = 200
RECOVERY_TIME    = 14
MORTALITY_RATE   = 0.02
INITIAL_INFECTED = 5
# ─────────────────────────────────────────────────────────────────────────────

def run_single(infection_rate):
    """Run one simulation to completion, return final counts."""
    model = EpidemicModel(
        n_agents=N_AGENTS,
        infection_rate=infection_rate,
        recovery_time=RECOVERY_TIME,
        mortality_rate=MORTALITY_RATE,
        initial_infected=INITIAL_INFECTED,
    )
    for _ in range(MAX_STEPS):
        infected = sum(1 for a in model.agents if a.state == State.INFECTED)
        if infected == 0:
            break
        model.step()

    df = model.datacollector.get_model_vars_dataframe()
    return {
        "peak_infected": df["Infected"].max(),
        "total_recovered": df["Recovered"].iloc[-1],
        "total_dead": df["Dead"].iloc[-1],
        "steps_to_end": len(df) - 1,
        "history": df,
    }

def batch_run():
    print("Running batch experiments...\n")

    results = {rate: [] for rate in INFECTION_RATES}

    for rate in INFECTION_RATES:
        for run in range(RUNS_PER_RATE):
            print(f"  Infection rate {rate:.1f}  |  run {run + 1}/{RUNS_PER_RATE}")
            results[rate].append(run_single(rate))

    # ── Aggregate results ────────────────────────────────────────────────────
    avg_peak      = []
    avg_recovered = []
    avg_dead      = []
    avg_steps     = []

    for rate in INFECTION_RATES:
        avg_peak.append     (np.mean([r["peak_infected"]   for r in results[rate]]))
        avg_recovered.append(np.mean([r["total_recovered"] for r in results[rate]]))
        avg_dead.append     (np.mean([r["total_dead"]      for r in results[rate]]))
        avg_steps.append    (np.mean([r["steps_to_end"]    for r in results[rate]]))

    # ── Plot ─────────────────────────────────────────────────────────────────
    fig, axes = plt.subplots(2, 2, figsize=(13, 9), facecolor="#1a1a2e")
    fig.suptitle("Batch Experiment Results — Varying Infection Rate",
                 color="white", fontsize=14, fontweight="bold")

    plot_data = [
        (axes[0, 0], avg_peak,      "Peak Infected",          "#e84040"),
        (axes[0, 1], avg_recovered, "Total Recovered (final)","#3399ee"),
        (axes[1, 0], avg_dead,      "Total Dead (final)",     "#aaaaaa"),
        (axes[1, 1], avg_steps,     "Steps Until No Infected","#f0a500"),
    ]

    x = [str(r) for r in INFECTION_RATES]

    for ax, values, title, color in plot_data:
        ax.set_facecolor("#16213e")
        ax.bar(x, values, color=color, alpha=0.85, width=0.5)
        ax.set_title(title, color="white", fontsize=11)
        ax.set_xlabel("Infection Rate", color="#aaaacc")
        ax.tick_params(colors="white")
        for spine in ax.spines.values():
            spine.set_edgecolor("#444466")
        # label each bar with its value
        for i, v in enumerate(values):
            ax.text(i, v + max(values) * 0.01, f"{v:.1f}",
                    ha="center", color="white", fontsize=9)

    plt.tight_layout(rect=[0, 0, 1, 0.95])

    output_file = "batch_results.png"
    plt.savefig(output_file, dpi=150, bbox_inches="tight", facecolor="#1a1a2e")
    print(f"\nPlot saved as '{output_file}'")
    plt.show()

if __name__ == "__main__":
    batch_run()