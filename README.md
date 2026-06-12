# HAIant Private Cloud

HAIant Private Cloud is a FastAPI-based private messaging service for direct chat, team chat, file transfer, and lightweight mobile account management. It exposes both HTTP APIs and a WebSocket endpoint so clients can combine persistent real-time messaging with standard REST-style operations.

## Features

- One-to-one real-time messaging over WebSocket
- Team messaging for multi-user conversations
- File upload, download, and upload progress tracking
- Friend request and friendship management
- Unread message counters and session summaries
- Mobile account sign-up, sign-in, and profile update APIs
- SQLite-based local persistence with automatic schema initialization
- Swagger UI served from the local `/docs` endpoint

## Tech Stack

- Python 3.13 recommended
- FastAPI
- Uvicorn
- WebSockets
- SQLite
- Pydantic

## Project Structure

```text
.
|-- config/          # Database schema definition
|-- service/         # Business logic for users, teams, sessions, and messages
|-- static/          # Static assets, including Swagger UI resources
|-- test/            # Test-related files
|-- uploads/         # Uploaded files
|-- utils/           # Database and WebSocket connection helpers
|-- main.py          # FastAPI application entry point
|-- params_type.py   # Pydantic request models
|-- requirements.txt # Python dependencies
```

## Prerequisites

- Python 3.13 or a compatible modern Python 3 version
- `pip`

## Installation

### Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### macOS or Linux

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run the Server

```bash
python main.py --port 8080
```

The service listens on `0.0.0.0` and will be available at:

- API root: `http://localhost:8080`
- Swagger UI: `http://localhost:8080/docs`

## Data and Runtime Directories

The application creates and uses the following local resources automatically:

- `message_server.db`: SQLite database file
- `logs/`: rotating server and access logs
- `uploads/`: uploaded file storage

The database schema is defined in `config/schema.json` and is initialized automatically when the app starts.

## API Overview

### Health Check

- `GET /check`

Returns a simple success response to verify the service is running.

### User and Session APIs

- `GET /user`
- `GET /v1/friends`
- `GET /v1/session`
- `GET /uts`
- `GET /unread`
- `GET /history`

These endpoints support user discovery, friendship-based lists, session summaries, unread counts, and direct-message history.

### Friendship APIs

- `POST /v1/friend/approve`
- `POST /v1/friend/update`

These endpoints approve a friend request or update friendship metadata such as a remark name.

### Team APIs

- `GET /team`
- `POST /team`
- `POST /team/{team_id}`
- `GET /team/message`
- `GET /user/teams`
- `POST /team/msg/read`
- `POST /exit/team`

These endpoints support creating teams, updating team membership, querying team details, loading team chat history, and marking team messages as read.

### Message Read State APIs

- `POST /read/{id}`
- `POST /readall`

These endpoints update one or more direct messages to read status.

### File APIs

- `POST /upload`
- `GET /download`
- `GET /progress`

The upload API supports direct user delivery and team delivery. The current maximum upload size is `100 MB`.

### Mobile Account APIs

- `POST /v1/mobile/sign_up`
- `POST /v1/mobile/sign_in`
- `POST /v1/mobile/update`

These endpoints manage mobile-style accounts stored in the `Mobile_User` table. A deterministic `unique_id` is generated from the username and is also used as the messaging identity.

## WebSocket API

### Endpoint

```text
ws://localhost:8080/ws?username=<display_name>&mac_addr=<user_id>
```

`mac_addr` is the user identity used by the messaging layer. For mobile users, this is typically the `unique_id` returned by the sign-up or sign-in API.

### Connection Flow

After a successful connection, the server sends a confirmation message:

```json
{
  "category": "connected",
  "context": "socket-id"
}
```

### Supported Client Message Categories

- `message`: send a direct message to another user
- `team_message`: send a message to a team
- `add_friend`: create a friend request
- `ping`: keep the connection alive and receive a `pong`

### Direct Message Example

Client to server:

```json
{
  "category": "message",
  "source": "user-a-id",
  "target": "user-b-id",
  "context_type": "text",
  "context": "Hello"
}
```

Server to client:

```json
{
  "category": "message",
  "source": "user-a-id",
  "source_name": "Alice",
  "target": "user-b-id",
  "target_name": "Bob",
  "message_id": 101,
  "context_type": "text",
  "context": "Hello"
}
```

### Team Message Example

Client to server:

```json
{
  "category": "team_message",
  "source": "user-a-id",
  "team_id": 5,
  "context_type": "text",
  "context": "Hello team"
}
```

Server to client:

```json
{
  "category": "team_message",
  "source": "user-a-id",
  "source_name": "Alice",
  "team_id": 5,
  "team_name": "Engineering",
  "context_type": "text",
  "context": "Hello team",
  "message_id": 88
}
```

### Friend Request Example

```json
{
  "category": "add_friend",
  "source": "user-a-id",
  "target": "user-b-id",
  "message": "Please add me"
}
```

### Heartbeat Example

Client to server:

```json
{
  "category": "ping"
}
```

Server to client:

```json
{
  "category": "pong",
  "timestamp": 1750000000
}
```

Connections that remain inactive for more than 5 minutes are cleaned up by the server heartbeat task.

## File Upload Example

Use `multipart/form-data` with:

- `file`: the binary file
- `origin_path`: original client-side path
- `source`: sender user ID
- `target`: target user ID for direct file delivery, optional
- `team_id`: target team ID for team file delivery, optional

Example:

```bash
curl -X POST "http://localhost:8080/upload" \
  -F "file=@example.pdf" \
  -F "origin_path=/home/user/example.pdf" \
  -F "source=user-a-id" \
  -F "target=user-b-id"
```

## Sample Mobile Account Requests

### Sign Up

```bash
curl -X POST "http://localhost:8080/v1/mobile/sign_up" \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"alice\",\"password\":\"hashed-password\",\"nickname\":\"Alice\"}"
```

### Sign In

```bash
curl -X POST "http://localhost:8080/v1/mobile/sign_in" \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"alice\",\"password\":\"hashed-password\"}"
```

### Update Mobile Profile

```bash
curl -X POST "http://localhost:8080/v1/mobile/update" \
  -H "Content-Type: application/json" \
  -d "{\"unique_id\":\"user-unique-id\",\"nickname\":\"Alice Cooper\",\"password\":\"new-hashed-password\"}"
```

## Notes and Limitations

- CORS is currently fully open with `allow_origins=["*"]`.
- Passwords are stored exactly as provided by the client. In production, the client or server should ensure proper password hashing and security controls.
- Uploaded files and message data are persisted locally, so deployment should consider storage, backup, and access protection.
- The service currently uses SQLite, which is simple to deploy but may not be ideal for high-concurrency production workloads.

## Development Tips

- Formatting is configured with Black and isort in `pyproject.toml`.
- The Swagger UI is mounted manually at `/docs` and served from the local `static/` directory.
- If you modify the schema in `config/schema.json`, the app will attempt to reconcile table structure on startup.

## License

No license file is included in this repository. Add one if you plan to distribute or open-source this project.
