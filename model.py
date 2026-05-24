import mesa
import random
from enum import Enum

class State(Enum):
    SUSCEPTIBLE = 0
    INFECTED = 1
    RECOVERED = 2
    DEAD = 3

class PersonAgent(mesa.Agent):
    def __init__(self, model, state=State.SUSCEPTIBLE):
        super().__init__(model)
        self.state = state
        self.infection_timer = 0

    def move(self):
        possible_steps = self.model.grid.get_neighborhood(
            self.pos, moore=True, include_center=False
        )
        new_position = self.random.choice(possible_steps)
        self.model.grid.move_agent(self, new_position)

    def infect_neighbors(self):
        neighbors = self.model.grid.get_neighbors(self.pos, moore=True, include_center=False)
        for neighbor in neighbors:
            if neighbor.state == State.SUSCEPTIBLE:
                if self.random.random() < self.model.infection_rate:
                    neighbor.state = State.INFECTED
                    neighbor.infection_timer = 0

    def step(self):
        if self.state == State.INFECTED:
            self.move()
            self.infect_neighbors()
            self.infection_timer += 1
            if self.infection_timer >= self.model.recovery_time:
                if self.random.random() < self.model.mortality_rate:
                    self.state = State.DEAD
                else:
                    self.state = State.RECOVERED
        elif self.state == State.SUSCEPTIBLE:
            self.move()


class EpidemicModel(mesa.Model):
    def __init__(self, n_agents=200, width=40, height=40,
                 infection_rate=0.3, recovery_time=14, mortality_rate=0.02,
                 initial_infected=5):
        super().__init__()
        self.n_agents = n_agents
        self.width = width
        self.height = height
        self.infection_rate = infection_rate
        self.recovery_time = recovery_time
        self.mortality_rate = mortality_rate

        self.grid = mesa.space.MultiGrid(width, height, True)

        self.datacollector = mesa.DataCollector(
            model_reporters={
                "Susceptible": lambda m: sum(1 for a in m.agents if a.state == State.SUSCEPTIBLE),
                "Infected": lambda m: sum(1 for a in m.agents if a.state == State.INFECTED),
                "Recovered": lambda m: sum(1 for a in m.agents if a.state == State.RECOVERED),
                "Dead": lambda m: sum(1 for a in m.agents if a.state == State.DEAD),
            }
        )

        for i in range(n_agents):
            state = State.INFECTED if i < initial_infected else State.SUSCEPTIBLE
            agent = PersonAgent(self, state=state)
            x = self.random.randrange(self.width)
            y = self.random.randrange(self.height)
            self.grid.place_agent(agent, (x, y))

        self.datacollector.collect(self)

    def step(self):
        self.agents.shuffle_do("step")
        self.datacollector.collect(self)