import matplotlib.pyplot as plt
import numpy as np

# Constants for visualization
FIGURE_SIZE = (8, 8)
POINT_SIZE = 10
COLORS = ['blue', 'green', 'orange', 'red']

class Visualization:
    def __init__(self, simulation_data, space_size):
        self.simulation_data = simulation_data
        self.space_size = space_size

    def plot_agent_positions(self, step):
        positions = np.array(self.simulation_data[step])
        plt.figure(figsize=FIGURE_SIZE)
        plt.scatter(positions[:, 0], positions[:, 1], s=POINT_SIZE, c=COLORS[0])
        plt.xlim(0, self.space_size)
        plt.ylim(0, self.space_size)
        plt.xlabel("X Position")
        plt.ylabel("Y Position")
        plt.title(f"Agent Positions at Step {step}")
        plt.grid(True)
        plt.show()

    def plot_trajectory(self, agent_index):
        trajectory = [step[agent_index] for step in self.simulation_data]
        trajectory = np.array(trajectory)

        plt.figure(figsize=FIGURE_SIZE)
        plt.plot(trajectory[:, 0], trajectory[:, 1], c=COLORS[1], linewidth=2)
        plt.scatter(trajectory[:, 0], trajectory[:, 1], s=POINT_SIZE, c=COLORS[2])
        plt.xlim(0, self.space_size)
        plt.ylim(0, self.space_size)
        plt.xlabel("X Position")
        plt.ylabel("Y Position")
        plt.title(f"Trajectory of Agent {agent_index}")
        plt.grid(True)
        plt.show()

    def visualize_all_agents(self):
        from matplotlib.animation import FuncAnimation

        fig, ax = plt.subplots(figsize=FIGURE_SIZE)
        ax.set_xlim(0, self.space_size)
        ax.set_ylim(0, self.space_size)
        scatter = ax.scatter([], [], s=POINT_SIZE, c=COLORS[0])

        def init():
            scatter.set_offsets([])
            return scatter,

        def update(frame):
            positions = np.array(self.simulation_data[frame])
            scatter.set_offsets(positions)
            return scatter,

        ani = FuncAnimation(fig, update, frames=len(self.simulation_data), init_func=init, blit=True)
        plt.xlabel("X Position")
        plt.ylabel("Y Position")
        plt.title("Agent Movements Over Time")
        plt.show()

    def analyze_interactions(self):
        interaction_distances = []

        for step in self.simulation_data:
            step_distances = []
            for i, agent_pos in enumerate(step):
                for j, other_agent_pos in enumerate(step):
                    if i != j:
                        distance = np.linalg.norm(np.array(agent_pos) - np.array(other_agent_pos))
                        step_distances.append(distance)

            interaction_distances.append(np.mean(step_distances))

        plt.figure(figsize=FIGURE_SIZE)
        plt.plot(range(len(interaction_distances)), interaction_distances, c=COLORS[3], linewidth=2)
        plt.xlabel("Simulation Step")
        plt.ylabel("Average Interaction Distance")
        plt.title("Average Distance Between Agents Over Time")
        plt.grid(True)
        plt.show()

    def real_time_update(self, new_simulation_data):
        self.simulation_data = new_simulation_data
        self.visualize_all_agents()  # update visualization with new data

# Example usage
if __name__ == "__main__":
    # Example data for testing
    space_size = 100
    example_simulation_data = [
        [(10, 10), (20, 20), (30, 30), (40, 40)],
        [(12, 12), (22, 22), (32, 32), (42, 42)],
        [(14, 14), (24, 24), (34, 34), (44, 44)],
    ]

    visualization = Visualization(example_simulation_data, space_size)
    visualization.plot_agent_positions(step=1)
    visualization.plot_trajectory(agent_index=0)
    visualization.visualize_all_agents()
    visualization.analyze_interactions()
