# ⚽ Football Manager Backend Pro

A REST API built with **Python**, **Flask**, and **SQLite**.

## Features

- View all players
- Add new players
- SQLite database
- JSON API responses

## Technologies Used

- Python
- Flask
- SQLite
- Gunicorn

## Installation

Clone the repository:

```bash
git clone https://github.com/akinfenwa0/football-manager-backend.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create the database:

```bash
python database.py
```

Run the application:

```bash
python app.py
```

Visit:

```
http://127.0.0.1:5000
```

## API Endpoints

### Home

```
GET /
```

### Get All Players

```
GET /players
```

### Add Player

```
POST /players
```

Example JSON:

```json
{
    "name": "Saka",
    "position": "RW",
    "rating": 87
}
```

## Author

**Daniel Akinfenwa**
