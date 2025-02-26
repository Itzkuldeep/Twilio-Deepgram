# Twilio-Deepgram Project

## Overview
The Twilio-Deepgram project is designed to facilitate real-time communication between Twilio and Deepgram services. It allows for the processing of audio streams, enabling functionalities such as text-to-speech and speech recognition.

## Project Structure
```
Twilio-Deepgram
├── config.py
├── server.py
├── database.sql
├── deepgram_config.py
├── Healthcare.py
├── test_call.py
├── test_to_speech.py
├── prompts
│   ├── system_prompt.txt
│   └── test.txt
├── README.md
├── requirements.txt
├── .env
├── .gitignore
```

## Files Description

### config.py
This file contains configuration settings for the application, including database connection details and other environment-specific variables.

### server.py
The main entry point of the application. It handles WebSocket connections and manages the interaction between Twilio and Deepgram services.

### database.sql
SQL script to set up the initial database schema for storing doctor information.

### deepgram_config.py
Contains configuration and function definitions for interacting with the Deepgram API.

### Healthcare.py
Contains various functions for handling healthcare-related tasks, such as booking appointments and retrieving doctor availability.

### test_call.py
Script to test making a call using the Twilio API.

### test_to_speech.py
Script to test text-to-speech functionality using the Deepgram API.

### prompts/system_prompt.txt
Contains the system prompt used by the AI assistant.

### prompts/test.txt
Contains test prompt data for the AI assistant.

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
4. Set up your environment variables in a `.env` file based on the configuration in `config.py`. Example:
   ```
   DEEPGRAM_API_KEY=your_deepgram_api_key
   TWILIO_ACCOUNT_SID=your_twilio_account_sid
   TWILIO_AUTH_TOKEN=your_twilio_auth_token
   TWILIO_PHONE_NUMBER=your_twilio_phone_number
   ```

5. Set up the database:
   ```
   mysql -u root -p < database.sql
   ```

## Usage
To start the server, run:
```
python server.py
```
The server will start listening for WebSocket connections on `localhost:5000`.

After starting the server, run the following script to initiate a call to the given number:
```
python test_call.py
```
This will make a call to the specified number using the Twilio API.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.