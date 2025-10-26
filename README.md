# Branches in Trouble

## The Challenge

Your goal is to find a secret credential that was accidentally committed to a non-main branch in this repository. Even though the developer tried to remove it, it still exists in the commit history. You must then use that key to authenticate to a hidden server endpoint to get the flag.

## How to run the application

1.  Install the dependencies:
    ```
    pip install -r requirements.txt
    ```
2.  Run the Flask application:
    ```
    python app.py
    ```
3.  Open your browser and go to `http://127.0.0.1:5000`

## Your Task

1.  Explore the git branches and their commit history.
2.  Find the secret key that was accidentally committed.
3.  Use the frontend to enter the key and get the flag.
