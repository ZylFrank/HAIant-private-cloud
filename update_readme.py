import os

new_readme = """# HAIant Private Cloud

This is the private cloud communication service of HAIant. By liberalizing the deployment of communication forwarding services, more users can realize online communication flexibly. At the same time, users' message data will be securely stored in the cloud server. Please pay strict attention to data security.

## How to deploy

```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment (Linux/macOS)
source ./venv/bin/activate
# Or on Windows:
# .\\venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt

# Start the service
python main.py --port 8080
```

## REST API Documentation

Since this project is built with FastAPI, you can view the interactive REST API documentation (Swagger UI) by navigating to `http://localhost:8080/docs` in your browser after the service has started.

## WebSocket (WS) API

### 1. Send Message to User (One-to-One)

`client -> server`

```json
{
    "category": "message",
    "source": "Sender's MAC address",
    "target": "Receiver's MAC address",
    "context_type": "text",
    "context": "Message content"
}
```

`server -> client`

*Text Message:*
```json
{
    "category": "message",
    "source": "Sender's MAC address",
    "source_name": "Sender's name",
    "target": "Receiver's MAC address",
    "target_name": "Receiver's name",
    "message_id": "Unique message ID",
    "context_type": "text",
    "context": "Message string"
}
```

*File Message:*
```json
{
    "category": "message",
    "source": "Sender's MAC address",
    "source_name": "Sender's name",
    "target": "Receiver's MAC address",
    "target_name": "Receiver's name",
    "message_id": "Unique message ID",
    "context_type": "file",
    "context": {
        "filename": "File UUID",
        "size": "File size",
        "origin_name": "Original file name",
        "origin_path": "Original file path",
        "file_id": "File record ID"
    }
}
```

### 2. Send Message to Team (Group Chat)

`client -> server`

```json
{
    "category": "team_message",
    "source": "Sender's MAC address",
    "team_id": "Team ID",
    "context_type": "text",
    "context": "Message content"
}
```

`server -> client`

*Text Message:*
```json
{
    "category": "team_message",
    "source": "Sender's MAC address",
    "source_name": "Sender's name",
    "team_id": "Team ID",
    "team_name": "Team name",
    "context_type": "text",
    "context": "Message string",
    "message_id": "Unique message ID"
}
```

*File Message:*
```json
{
    "category": "team_message",
    "source": "Sender's MAC address",
    "source_name": "Sender's name",
    "team_id": "Team ID",
    "team_name": "Team name",
    "context_type": "file",
    "context": {
        "filename": "File UUID",
        "size": "File size",
        "origin_name": "Original file name",
        "origin_path": "Original file path",
        "file_id": "File record ID"
    },
    "message_id": "Unique message ID"
}
```

### 3. Add Friend (Friend Request)

`client -> server`

```json
{
    "category": "add_friend",
    "source": "Sender's MAC address",
    "target": "Receiver's MAC address",
    "message": "Verification message / Friend request greeting"
}
```
"""

with open("README.md", "w", encoding="utf-8") as f:
    f.write(new_readme)
