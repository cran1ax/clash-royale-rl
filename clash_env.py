import gymnasium as gym
from gymnasium import spaces
import numpy as np
import cv2
import mss

class ClashRoyaleEnv(gym.Env):
    """Custom Environment that follows standard gymnasium interface"""
    
    def __init__(self):
        super(ClashRoyaleEnv, self).__init__()
        
        # 1. THE ACTION SPACE (Card choice, X, Y)
        self.action_space = spaces.MultiDiscrete([5, 10, 15])
        
        # 2. THE OBSERVATION SPACE (240x160 RGB image)
        self.observation_space = spaces.Box(
            low=0, 
            high=255, 
            shape=(240, 160, 3), 
            dtype=np.uint8
        )
        
        # 3. INITIALIZE SCREEN CAPTURE
        self.sct = mss.mss()
        
        # Define the exact pixel coordinates of your emulator window on your monitor.
        # You will need to change these numbers to perfectly frame your emulator!
        self.monitor = {"top": 45, "left": 665, "width": 0, "height": -3}

    def _get_observation(self):
        """Helper method to capture and process the screen"""
        # 1. Grab the raw pixels from the defined screen region
        raw_capture = np.array(self.sct.grab(self.monitor))
        
        # 2. MSS grabs images in BGRA (Blue, Green, Red, Alpha) format. 
        # We need to drop the Alpha (transparency) channel and convert to RGB.
        rgb_image = cv2.cvtColor(raw_capture, cv2.COLOR_BGRA2RGB)
        
        # 3. Resize the image to match our observation space.
        # Note: cv2.resize takes (width, height), which translates to numpy shape (height, width, channels)
        resized_image = cv2.resize(rgb_image, (160, 240))
        
        return resized_image

    def step(self, action):
        # (Emulator click automation will go here later)
        
        # Capture the screen after the action is taken
        observation = self._get_observation()
        
        reward = 0.0
        terminated = False 
        truncated = False  
        info = {}          
        
        return observation, reward, terminated, truncated, info

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        
        # (Menu navigation automation will go here later)
        
        observation = self._get_observation()
        info = {}
        return observation, info

    def close(self):
        # Properly close the screen capture thread when the environment shuts down
        self.sct.close()