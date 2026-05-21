import numpy as np
import matplotlib.pyplot as plt

# Constants
NUM_AGENTS = 50
INTERACTION_RADIUS = 5.0
SPACE_SIZE = 100
TIME_STEP = 0.1
SIMULATION_STEPS = 500

# Agent class
class Agent:
    def __init__(self, position, velocity):
        self.position = np.array(position)
        self.velocity = np.array(velocity)

    def update_position(self):
        self.position += self.velocity * TIME_STEP
        self.position %= SPACE_SIZE  # Wrap around the edges

    def interact_with_neighbours(self, neighbours):
        separation = np.zeros(2)
        alignment = np.zeros(2)
        cohesion = np.zeros(2)

        if neighbours:
            for neighbour in neighbours:
                # Separation: steer to avoid crowding nearby agents
                separation += (self.position - neighbour.position) / max(np.linalg.norm(self.position - neighbour.position), 1e-5)

                # Alignment: steer towards the average direction of neighbours
                alignment += neighbour.velocity

                # Cohesion: steer towards the average position of neighbours
                cohesion += neighbour.position

            separation /= len(neighbours)
            alignment /= len(neighbours)
            cohesion /= len(neighbours)

            cohesion -= self.position

        # Combine these behaviors
        self.velocity += separation * 0.1 + alignment * 0.05 + cohesion * 0.05
        self.velocity = self.velocity / max(np.linalg.norm(self.velocity), 1e-5)  # Normalize velocity

# Simulation class
class Simulation:
    def __init__(self, num_agents, interaction_radius):
        self.num_agents = num_agents
        self.interaction_radius = interaction_radius
        self.agents = self._initialize_agents()
        self.history = []

    def _initialize_agents(self):
        agents = []
        for _ in range(self.num_agents):
            position = np.random.rand(2) * SPACE_SIZE
            velocity = (np.random.rand(2) - 0.5) * 2
            agents.append(Agent(position, velocity))
        return agents

    def _find_neighbours(self, agent):
        neighbours = []
        for other_agent in self.agents:
            if other_agent != agent:
                distance = np.linalg.norm(agent.position - other_agent.position)
                if distance < self.interaction_radius:
                    neighbours.append(other_agent)
        return neighbours

    def run(self):
        self.history = []  # Reset history for new run
        for step in range(SIMULATION_STEPS):
            self.history.append([(agent.position[0], agent.position[1]) for agent in self.agents])

            # Update each agent's position and velocity
            for agent in self.agents:
                neighbours = self._find_neighbours(agent)
                agent.interact_with_neighbours(neighbours)
                agent.update_position()

    def visualize(self):
        plt.figure(figsize=(8, 8))

        for step in range(0, len(self.history), max(len(self.history) // 10, 1)):
            positions = np.array(self.history[step])
            plt.scatter(positions[:, 0], positions[:, 1], label=f"Step {step}")

        plt.xlim(0, SPACE_SIZE)
        plt.ylim(0, SPACE_SIZE)
        plt.xlabel("X-coordinate")
        plt.ylabel("Y-coordinate")
        plt.title("Swarm Behavior Over Time")
        plt.legend()
        plt.grid(True)  # Add grid for better visibility
        plt.show()

    def save_output(self, filename="simulation_output.npy"):
        np.save(filename, np.array(self.history))
        print(f"Simulation data saved to {filename}")

class SimulatorControl:
    def __init__(self):
        self.simulation = Simulation(NUM_AGENTS, INTERACTION_RADIUS)

    def update_num_agents(self, new_num_agents):
        global NUM_AGENTS
        NUM_AGENTS = new_num_agents
        self.simulation = Simulation(NUM_AGENTS, INTERACTION_RADIUS)
        self.simulation.run()
        self.refresh_visualization()  # Immediate visual update

    def update_interaction_radius(self, new_interaction_radius):
        global INTERACTION_RADIUS
        INTERACTION_RADIUS = new_interaction_radius
        self.simulation = Simulation(NUM_AGENTS, INTERACTION_RADIUS)
        self.simulation.run()
        self.refresh_visualization()  # Immediate visual update

    # Real-time update
    def refresh_visualization(self):
        self.simulation.visualize()

if __name__ == "__main__":
    # Initialize and run simulation
    simulator_control = SimulatorControl()
    simulator_control.simulation.run()

    # Visualize and save output
    simulator_control.simulation.visualize()
    simulator_control.simulation.save_output()

    # Example event listeners for GUI updates (to be integrated with a GUI framework)
    def on_button_click_run_simulation():
        simulator_control.simulation.run()
        simulator_control.simulation.visualize()

    def on_input_change_num_agents(new_num_agents):
        simulator_control.update_num_agents(new_num_agents)

    def on_input_change_interaction_radius(new_interaction_radius):
        simulator_control.update_interaction_radius(new_interaction_radius)
