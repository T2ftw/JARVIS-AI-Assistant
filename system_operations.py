from datetime import datetime
def get_time():
    return datetime.now().time()

def get_date():
    return datetime.now.date()

print("Date: ",get_date())
print("Time: ",get_time())
