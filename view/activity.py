class ActivityView:
    def __init__(self, activity_data):
        self.activity_data = activity_data

    def display(self):
        for activity in self.activity_data:
            print(f"Activity: {activity['name']}, Date: {activity['date']}, Duration: {activity['duration']} mins")