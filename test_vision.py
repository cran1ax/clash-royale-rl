import cv2
from clash_env import ClashRoyaleEnv

def main():
    env = ClashRoyaleEnv()
    print("Opening vision window. Press 'q' inside the window to close it.")
    
    while True:
        # Constantly pull frames using your environment's logic
        obs = env._get_observation()
        
        # OpenCV expects BGR color format for displaying images, so we flip it back just for this preview
        display_img = cv2.cvtColor(obs, cv2.COLOR_RGB2BGR)
        
        # Show the image in a window
        cv2.imshow("AI Vision Preview", display_img)
        
        # Break the loop if the 'q' key is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    env.close()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()