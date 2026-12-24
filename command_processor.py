import re
from system_operations import get_time,get_date

def process_command(command): # Receives whatever the user types (main.py)
    command_found = False


    if re.search(r"\b(time|timing|clock)\b",command.lower()):
            current_time = get_time()
            print(current_time)

    if re.search(r"\b(date|today|current date|today's date)\b",command.lower()):
            current_date = get_date()
            print(current_date)

    
    if not command_found:
        print("Sorry sir, I did not understand your command.")

    

     
    