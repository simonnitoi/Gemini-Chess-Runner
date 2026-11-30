# Gemini Chess Applier
No need to painstakingly relay board positioning between chat and board, make Gemini play chess in an automated format!
## How it Works
### Calling Gemini
- The FEN is given to `Call_Chess()` function in `Gemini-API-Caller.py`, which calls Gemini (default set to 4 Neon) in and requests the uci of it's favourite move of the position in square brackets (ex: "[e2e4]"). The string is extracted from the square brackets and returned as ouput.
- Timeout set to 120 seconds.
### Application
- If there is only one legal move, it is played immediately.
- If not, it calls Gemini on medium thinking mode. If the output throws an error (either timeout, illegal move, or formatting fail) it falls back to low thinking mode. If both fail, it plays the first move in the list of legal moves.
- Run it via either `Quick-Test.py` or point a GUI (verified with Cute Chess) to `Pointer.bat` which calls `GUI-Communicator.py`.
## Steps to Replicate
1. Clone the repository or download release.
2. Install the `chess` library, `google-genai`, and `python-dotenv`.
3. Create a `.env` file inside of the project folder containing your google gemini api key (GEMINI_API_KEY="asjfnsaknsa").
4. Run `Quick-Test.py` to verify it works.
5. Specify your file paths in `Pointer.bat`.
6. Install Cute Chess or other compatible GUI. Point it to the `Pointer.bat` file.
7. Make Gemini play chess!