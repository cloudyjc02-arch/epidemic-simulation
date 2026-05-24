import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.widgets import Button
from matplotlib.animation import FuncAnimation
import numpy as np
from model import EpidemicModel, State

# ── Simulation parameters ────────────────────────────────────────────────────
N_AGENTS         = 200
WIDTH, HEIGHT    = 40, 40
INFECTION_RATE   = 0.3
RECOVERY_TIME    = 14
MORTALITY_RATE   = 0.02
INITIAL_INFECTED = 5
# ─────────────────────────────────────────────────────────────────────────────

STATE_COLORS = {
    State.SUSCEPTIBLE: (0.18, 0.72, 0.38),
    State.INFECTED:    (0.90, 0.18, 0.18),
    State.RECOVERED:   (0.22, 0.50, 0.90),
    State.DEAD:        (0.15, 0.15, 0.15),
}

def build_grid_image(model):
    img = np.ones((model.height, model.width, 3))
    for agent in model.agents:
        x, y = agent.pos
        img[model.height - 1 - y, x] = STATE_COLORS[agent.state]
    return img

def run_visualization():
    model = EpidemicModel(
        n_agents=N_AGENTS,
        width=WIDTH, height=HEIGHT,
        infection_rate=INFECTION_RATE,
        recovery_time=RECOVERY_TIME,
        mortality_rate=MORTALITY_RATE,
        initial_infected=INITIAL_INFECTED,
    )

    fig = plt.figure(figsize=(14, 6), facecolor="#1a1a2e")
    fig.suptitle("Epidemic ABM Simulation", color="white",
                 fontsize=15, fontweight="bold", y=0.97)

    ax_grid = fig.add_axes([0.03, 0.12, 0.42, 0.78])
    ax_grid.set_facecolor("#1a1a2e")
    ax_grid.set_xticks([]); ax_grid.set_yticks([])

    ax_chart = fig.add_axes([0.55, 0.18, 0.42, 0.70])
    ax_chart.set_facecolor("#16213e")
    ax_chart.tick_params(colors="white")
    for spine in ax_chart.spines.values():
        spine.set_edgecolor("#444466")
    ax_chart.set_title("Population over Time", color="white", fontsize=11)
    ax_chart.set_xlabel("Step", color="#aaaacc")
    ax_chart.set_ylabel("Agents", color="#aaaacc")

    legend_handles = [
        mpatches.Patch(color=STATE_COLORS[State.SUSCEPTIBLE], label="Susceptible"),
        mpatches.Patch(color=STATE_COLORS[State.INFECTED],    label="Infected"),
        mpatches.Patch(color=STATE_COLORS[State.RECOVERED],   label="Recovered"),
        mpatches.Patch(color=STATE_COLORS[State.DEAD],        label="Dead"),
    ]
    ax_chart.legend(handles=legend_handles, loc="upper right",
                    facecolor="#1a1a2e", labelcolor="white", fontsize=8)

    grid_img = ax_grid.imshow(build_grid_image(model),
                               interpolation="nearest", aspect="equal")
    step_title = ax_grid.set_title("Agent Grid  [step 0]", color="white", fontsize=11)

    history = {k: [] for k in ("Susceptible", "Infected", "Recovered", "Dead")}
    line_colors = {
        "Susceptible": STATE_COLORS[State.SUSCEPTIBLE],
        "Infected":    STATE_COLORS[State.INFECTED],
        "Recovered":   STATE_COLORS[State.RECOVERED],
        "Dead":        STATE_COLORS[State.DEAD],
    }
    lines = {
        key: ax_chart.plot([], [], color=line_colors[key], linewidth=2)[0]
        for key in history
    }

    def collect_and_update():
        df = model.datacollector.get_model_vars_dataframe()
        for key in history:
            history[key] = df[key].tolist()
        steps = list(range(len(df)))
        for key, line in lines.items():
            line.set_data(steps, history[key])
        ax_chart.relim()
        ax_chart.autoscale_view()
        grid_img.set_data(build_grid_image(model))
        step_title.set_text(f"Agent Grid  [step {len(df)-1}]")

    collect_and_update()

    running = {"active": False}
    ani = {"obj": None}

    ax_btn_step = fig.add_axes([0.03, 0.02, 0.12, 0.07])
    ax_btn_run  = fig.add_axes([0.17, 0.02, 0.12, 0.07])
    ax_btn_stop = fig.add_axes([0.31, 0.02, 0.12, 0.07])

    btn_step = Button(ax_btn_step, "Step",   color="#2d2d5e", hovercolor="#44447e")
    btn_run  = Button(ax_btn_run,  "▶ Run",  color="#1b4332", hovercolor="#2d6a4f")
    btn_stop = Button(ax_btn_stop, "■ Stop", color="#4a1010", hovercolor="#7b2020")
    for btn in (btn_step, btn_run, btn_stop):
        btn.label.set_color("white")

    def on_step(_event=None):
        model.step()
        collect_and_update()
        fig.canvas.draw_idle()

    def on_run(_event):
        if running["active"]:
            return
        running["active"] = True
        def _animate(_frame):
            if not running["active"]:
                return
            infected = sum(1 for a in model.agents if a.state == State.INFECTED)
            if infected == 0:
                running["active"] = False
                return
            on_step()
        ani["obj"] = FuncAnimation(fig, _animate, interval=120, cache_frame_data=False)
        fig.canvas.draw_idle()

    def on_stop(_event):
        running["active"] = False
        if ani["obj"]:
            ani["obj"].event_source.stop()
            ani["obj"] = None

    btn_step.on_clicked(on_step)
    btn_run.on_clicked(on_run)
    btn_stop.on_clicked(on_stop)

    plt.show()

if __name__ == "__main__":
    run_visualization()