# Discord Rich Presence - GTA6

A simple Python application that displays "Erion Playing Grand Theft Auto 6" on your Discord status.

## Setup Instructions

### 1. Create a Discord Application

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application"
3. Give it a name (e.g., "GTA6 Presence")
4. Go to the "Rich Presence" tab
5. Click "Create Rich Presence"
6. Copy your **Application ID** (Client ID)

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the Script

Open `discord_presence.py` and replace `YOUR_CLIENT_ID_HERE` with your Discord Application ID:

```python
CLIENT_ID = "YOUR_ACTUAL_CLIENT_ID"
```

### 4. Run the Application

```bash
python discord_presence.py
```

Your Discord status will now show: **Erion Playing Grand Theft Auto 6**

### Optional: Add Custom Images

1. In your Discord application, go to "Rich Presence" > "Art Assets"
2. Upload an image (e.g., GTA6 logo)
3. Name it `gta6` (or update the `large_image` parameter in the script)
4. The script will use this image in your status

## Stopping the Application

Press `Ctrl+C` to stop the script and disconnect from Discord.

## Auto-Start on Windows Boot

To automatically run the Discord presence when your PC starts:

1. Press `Win + R`, type `shell:startup`, and press Enter
2. Copy the `start_discord_presence.bat` file to this folder
3. The app will now start automatically when you log into Windows

Alternatively, you can create a shortcut:
1. Right-click `start_discord_presence.bat`
2. Select "Create shortcut"
3. Press `Win + R`, type `shell:startup`, and press Enter
4. Move the shortcut to this folder

## Troubleshooting

- Make sure Discord is running on your computer
- Ensure you have enabled "Game Activity" in Discord settings
- If it doesn't connect, check that your Client ID is correct
- If the auto-start doesn't work, verify the batch file path is correct
