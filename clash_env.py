import gymnasium as gym
from gymnasium import spaces
import numpy as np

class ClashRoyaleEnv(gym.Env):
    """Custom Environment that follows standard gymnasium interface"""
    
    def __init__(self):
        super(ClashRoyaleEnv, self).__init__()
        
        # 1. THE ACTION SPACE (What the AI can do)
        # For example: [Card to play, X coordinate, Y coordinate]
        # Let's simplify the arena to a 10x15 grid, and 5 card choices (4 cards + "do nothing")
        self.action_space = spaces.MultiDiscrete([5, 10, 15])
        
        # 2. THE OBSERVATION SPACE (What the AI sees)
        # We will feed it a downscaled, grayscale or color image of the emulator screen.
        # Let's assume we resize the screen to 240x160 pixels with 3 color channels (RGB)
        self.observation_space = spaces.Box(
            low=0, 
            high=255, 
            shape=(240, 160, 3), 
            dtype=np.uint8
        )

    def step(self, action):
        # This function runs every single frame or "tick" of the AI.
        # 1. Translate the 'action' into a mouse click on the emulator.
        # 2. Wait a fraction of a second.
        # 3. Take a screenshot (the new observation).
        # 4. Calculate the reward (did we destroy a tower? did we lose health?).
        # 5. Check if the game is over.
        
        # For now, we return dummy data so the script doesn't crash
        observation = np.zeros((240, 160, 3), dtype=np.uint8)
        reward = 0.0
        terminated = False # True if a king tower falls or time runs out
        truncated = False  # True if we hit a hard time limit artificially
        info = {}          # Extra debug info
        
        return observation, reward, terminated, truncated, info

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        # This function runs at the start of a new match.
        # It should navigate the emulator back to the main menu and click "Battle".
        
        # Return the first frame of the new game
        observation = np.zeros((240, 160, 3), dtype=np.uint8)
        info = {}
        return observation, info

    def render(self):
        # Optional: Code to show what the AI is seeing on your screen
        pass