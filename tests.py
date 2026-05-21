import unittest
import numpy as np
from simulation import Agent, Simulation

class TestAgentBehavior(unittest.TestCase):
    def test_agent_initialization(self):
        """Test if the agent is initialized with correct position and velocity."""
        position = [10, 20]
        velocity = [1, -1]
        agent = Agent(position, velocity)

        np.testing.assert_array_equal(agent.position, np.array(position), "Agent position initialization failed.")
        np.testing.assert_array_equal(agent.velocity, np.array(velocity), "Agent velocity initialization failed.")

    def test_agent_position_update(self):
        """Test if the agent updates its position correctly based on velocity."""
        position = [10, 20]
        velocity = [1, -1]
        agent = Agent(position, velocity)

        agent.update_position()
        expected_position = np.array(position) + np.array(velocity) * 0.1
        expected_position %= 100  # Wrap around the edges

        np.testing.assert_array_almost_equal(agent.position, expected_position, "Agent position update failed.")

class TestSimulation(unittest.TestCase):
    def setUp(self):
        """Set up a simple simulation for testing."""
        self.simulation = Simulation(num_agents=10, interaction_radius=5.0)

    def test_simulation_initialization(self):
        """Test if the simulation initializes the correct number of agents."""
        self.assertEqual(len(self.simulation.agents), 10, "Simulation did not initialize the correct number of agents.")

    def test_agent_neighbour_detection(self):
        """Test if the simulation correctly identifies neighbors within the interaction radius."""
        agent = self.simulation.agents[0]
        agent.position = np.array([50, 50])

        # Place another agent within interaction radius
        neighbour = self.simulation.agents[1]
        neighbour.position = np.array([53, 53])

        # Place another agent outside interaction radius
        distant_agent = self.simulation.agents[2]
        distant_agent.position = np.array([70, 70])

        neighbours = self.simulation._find_neighbours(agent)

        self.assertIn(neighbour, neighbours, "Neighbour within interaction radius not detected.")
        self.assertNotIn(distant_agent, neighbours, "Agent outside interaction radius incorrectly detected as neighbour.")

    def test_simulation_run(self):
        """Test if the simulation runs for the correct number of steps and updates agent positions."""
        self.simulation.run()

        self.assertEqual(len(self.simulation.history), 500, "Simulation did not run for the correct number of steps.")

        # Check if agent positions are recorded in history
        for step in self.simulation.history:
            self.assertEqual(len(step), len(self.simulation.agents), "Agent positions not recorded correctly in history.")

class TestPerformanceMetrics(unittest.TestCase):
    def test_velocity_normalization(self):
        """Test if agent velocity is correctly normalized to prevent extreme values."""
        position = [10, 10]
        velocity = [100, 200]
        agent = Agent(position, velocity)

        neighbours = []  # No neighbors for this test
        agent.interact_with_neighbours(neighbours)

        # Normalize velocity
        magnitude = np.linalg.norm(agent.velocity)

        self.assertAlmostEqual(magnitude, 1.0, places=5, msg="Agent velocity normalization failed.")

    def test_average_distance_between_agents(self):
        """Test if the average distance between agents is calculated correctly."""
        # Create a simple simulation with fixed positions
        self.simulation = Simulation(num_agents=3, interaction_radius=5.0)
        self.simulation.agents[0].position = np.array([0, 0])
        self.simulation.agents[1].position = np.array([3, 4])  # Distance = 5
        self.simulation.agents[2].position = np.array([6, 8])  # Distance = 10

        distances = []
        for i, agent in enumerate(self.simulation.agents):
            for j, other_agent in enumerate(self.simulation.agents):
                if i != j:
                    distances.append(np.linalg.norm(agent.position - other_agent.position))

        average_distance = np.mean(distances)
        self.assertAlmostEqual(average_distance, 7.5, places=1, msg="Average distance between agents calculated incorrectly.")

if __name__ == "__main__":
    unittest.main()