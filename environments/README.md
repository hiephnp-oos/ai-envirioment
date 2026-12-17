# Local setup

Use Python 3.9+ and the standard library. No package install, API keys or network required. From the repository root run `python3 -m unittest discover -s tests -v`. On Windows use `py -3` in place of `python3`.

Open the checkout in an agent with file access and ask it to read AGENTS.md. Confirm retrieval before relying on routing. Manual smoke test with `pm only: Create a file named demo.txt` should return a prompt and leave the filesystem unchanged.
