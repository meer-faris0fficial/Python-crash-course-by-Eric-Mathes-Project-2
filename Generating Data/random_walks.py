import matplotlib.pyplot as plt
from random import choice

class RandomWalk:
    """A class to generate the random walk."""
    
    def __init__(self, num_points = 5000): # 5000 is the value of dots that appear on the graph
        """initialize attribute of the walk."""
        self.num_points = num_points
        
        # all walks starts at (0,0)
        self.x_values = [0]
        self.y_values = [0]
        
    def fill_walk(self):
        """calculate all points in the walk"""
        
        # keep taking the steps utill the walk reaches the desired length
        while len(self.x_values) < self.num_points:
            
            # Decide which direction to go and how far to go in that direction.     
            x_direction = choice([1,-1])
            x_distance = choice([0, 1, 2, 3, 4])
            x_step = x_distance * x_direction
            
            y_direction = choice([1,-1])
            y_distance = choice([0, 1, 2, 3, 4])
            y_step = y_distance * y_direction
            
            # Rejects moves that go nowhere
            if x_step == 0 and y_step == 0:
                continue # skip the iteration
            
            x = self.x_values[-1] + x_step
            y = self.y_values[-1] + y_step
            
            self.x_values.append(x)
            self.y_values.append(y)        

# to be continued till rw_visual.py