import time
import random

class TrafficController:
    """
    A foundational Traffic Controller simulation for optimizing intersection flow.
    In a real scenario, this would interface with a camera feed or SUMO TraCI.
    """
    def __init__(self, intersections):
        # A simple state map for our intersections:
        # dict mapping intersection_id -> list of incoming lane queue lengths
        self.intersections = {i: [0, 0, 0, 0] for i in intersections}
    
    def update_queues(self):
        """Mock sensor reading: Generate random vehicles arriving at intersections."""
        for inst in self.intersections:
            for lane in range(4):
                # Random arrival rate
                if random.random() > 0.5:
                    self.intersections[inst][lane] += random.randint(1, 3)

    def optimize_signal(self):
        """
        Calculates the optimal green light duration based on the lane with the 
        max queue. This is a very basic greedy strategy.
        """
        print("\n--- Gathering Real-Time Traffic Data ---")
        for inst, queues in self.intersections.items():
            max_queue = max(queues)
            lane_idx = queues.index(max_queue)
            
            # Simple proportional control
            green_time = max(10, min(60, max_queue * 2))
            
            print(f"Intersection {inst}: Queue lengths {queues} | "
                  f"Max queue on Lane {lane_idx} ({max_queue} vehicles) -> "
                  f"Assigning {green_time}s Green Signal.")
            
            # Simulate processing cars
            cleared_cars = min(max_queue, green_time // 2)
            self.intersections[inst][lane_idx] -= cleared_cars
            
            # Reduce other queues slightly to simulate right-turns on red etc.
            for i in range(4):
                if i != lane_idx and self.intersections[inst][i] > 0:
                     if random.random() > 0.8:
                         self.intersections[inst][i] -= 1

if __name__ == "__main__":
    print("Starting Traffic Management System Initialization...")
    controller = TrafficController(intersections=["A", "B"])
    
    # Run a brief simulation loop
    try:
        for step in range(5):
            print(f"\n[Time Step {step + 1}]")
            controller.update_queues()
            controller.optimize_signal()
            time.sleep(1) # Sleep to simulate real-time processing
    except KeyboardInterrupt:
        print("\nSystem Halted by User.")
    
    print("\nSimulation ended. System Ready.")
