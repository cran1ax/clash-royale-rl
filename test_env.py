from clash_env import ClashRoyaleEnv

def main():
    print("Initializing environment...")
    env = ClashRoyaleEnv()
    
    # Reset the environment to start
    obs, info = env.reset()
    print(f"Initial observation shape: {obs.shape}")
    
    print("\nRunning 5 random steps...")
    for i in range(5):
        # Sample a random action from our defined action_space
        action = env.action_space.sample()
        
        # Pass the action to the environment
        obs, reward, terminated, truncated, info = env.step(action)
        
        print(f"Step {i+1}:")
        print(f"  Action taken: {action} (Card: {action[0]}, X: {action[1]}, Y: {action[2]})")
        print(f"  Observation shape: {obs.shape}")
        print(f"  Reward: {reward}")
        
        # If the game ended, reset it
        if terminated or truncated:
            print("Match ended. Resetting...")
            obs, info = env.reset()

    print("\nEnvironment test passed!")
    env.close()

if __name__ == "__main__":
    main()