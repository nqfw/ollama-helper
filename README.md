# Career and Education Helper

## Prerequisites:
- Have ollama installed locally with the deepseek-r1:8b model loaded locally -> https://ollama.com/
- Have Python 3.8+ installed and running.

## Setup:
- Install required python packages via pip, run:
   ```bash
   pip install -r requirements.txt
   ```
## Usage:
- Run the file accordingly via:
   ```bash
   python ollama-project.py
   ```
- Upon being prompted, enter a suitable user_id (a mock dictionary has been provided with student details)
- Then, follow-up queries can be asked if needed.

## Note: 
- If the user ID cannot be found, the program will exit and ask you to re-enter a correct one.
- This requires you to already have Ollama setup, will fail otherwise as the model runs locally.

