import random
from datetime import datetime

def get_traffic_multiplier():
    current_hour = datetime.now().hour
    if current_hour in [7,8,17,18]:
        return random.uniform(1.2, 1.5)  
    return random.uniform(1.0, 1.2)
