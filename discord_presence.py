import time
from pypresence import Presence

# Discord Application ID (you need to create one at https://discord.com/developers/applications)
CLIENT_ID = "1521692255516098740"

def main():
    # Initialize the Discord client
    RPC = Presence(CLIENT_ID)
    
    try:
        RPC.connect()
        print("Connected to Discord Rich Presence!")
        
        # Set the presence
        # Note: To show a logo, you must upload an image named "gta6" to your Discord application
        # Go to Discord Developer Portal > Your App > Rich Presence > Art Assets > Upload
        RPC.update(
            state="Playing Grand Theft Auto 6",
            details="Erion",
            large_image="gta6",  # Upload an image with this name to your Discord app
            large_text="Grand Theft Auto 6",
            start=int(time.time())
        )
        
        print("Status set: Erion Playing Grand Theft Auto 6")
        print("Press Ctrl+C to stop...")
        
        # Keep the script running
        while True:
            time.sleep(15)  # Heartbeat every 15 seconds
            
    except Exception as e:
        print(f"Error: {e}")
    finally:
        RPC.close()
        print("Disconnected from Discord.")

if __name__ == "__main__":
    main()
