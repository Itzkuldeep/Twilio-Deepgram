# Twilio-Deepgram Project

## Overview
The Twilio-Deepgram project is designed to facilitate real-time communication between Twilio and Deepgram services. It allows for the processing of audio streams, enabling functionalities such as text-to-speech and speech recognition.

## Project Structure
```
Twilio-Deepgram
├── config.py
├── server.py
├── database
│   ├── models.py
│   ├── database.py
│   └── utils.py
├── README.md
```

## Files Description

### config.py
This file contains configuration settings for the application, including database connection details and other environment-specific variables.

### server.py
The main entry point of the application. It handles WebSocket connections and manages the interaction between Twilio and Deepgram services.

### database/models.py
Defines the data models for the application. It includes classes that represent the structure of the database tables for storing doctor and patient information.

### database/database.py
Manages the database connection and provides functions for interacting with the database, such as creating, reading, updating, and deleting records.

### database/utils.py
Contains utility functions that assist with database operations, such as data validation, formatting, and other helper functions.

## Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd Twilio-Deepgram
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Set up your environment variables in a `.env` file based on the configuration in `config.py`.

## Usage
To start the server, run:
```
python server.py
```
The server will start listening for WebSocket connections on `localhost:5000`.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.