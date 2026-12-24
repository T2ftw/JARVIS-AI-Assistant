from system_operations import get_time,get_date

def process_command(command): # Receives whatever the user types (main.py)
    if "time" in command.lower():
        get_time()
    