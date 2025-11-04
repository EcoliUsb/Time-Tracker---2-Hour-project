# Setup: Imports & Welcome
from datetime import datetime

print("Welcome to your Time Tracker!")
print("This tool helps you record ")


# Step one: Define Basic Functions

def start_activity(activity_name):
    # """
    # Starts tracking a new activity.
    # Returns a dictionary entry with the activity name and start time.
    # """
    start_time = datetime.now()
    print(f"Started '{activity_name}' at {start_time.strftime('%H:%M:%S')}")
    return {"activity": activity_name, "start": start_time, "end": None}

def end_activity(activity_entry):
    # """
    # Ends a currentyly tracked activity.
    # Adds the end time to the activity entry and calculates duration.
    # """
end_time = datetime.now()
activity_entry["end"] = end_time
duration = end_time - activity_entry["start"]
print(f"Ended '{activity_entry['activity']}' at {end_time.strftime('%H:%M:%S')}")
print(f"Duration: {round(duration.total_seconds() / 60, 2)} minutes")
return duration.total_seconds() / 60 # return duration in min

#Step two: Data Storage

activity_log = []

#Step three: User Interaction Loop

def time_tracker():
    # """
    # main program loop for logging and reviewing activities
    # """
    print("\nType 'start' to begin an activity, 'stop' to end it, or 'report' for a summary.")
    print("Type 'exit' when done.\n" )

    current_activity = None

    while True:
        command = input("Command (start/stop/report/exit): ").lower()

        if command == "start":
            if current_activity:
                print("⚠️ You already have an activity running. Stop it before starting another.")
                continue
            name = input("Enter activity name: ")
            current_activity = start_activity(name)

        elif command == "stop":
            if not current_activity:
                print("⚠️ No activity is currently running.")
                continue
            duration = end_activity(current_activity)
            current_activity["duration_min"] = duration
            activity_log.append(current_activity)
            current_activity = None

        elif command == "report":
            show_report(activity_log)

        elif command == "exit":
            if current_activity:
                print("⚠️ You have an active activity. Stop it before exiting.")
            else:
                print("Goodbye! Remember: awareness is the first step to improvement.")
                break

        
        else:
            print("Invalid command. Try 'start', 'stop', 'report', or 'exit'.")


# Step four: reporting function

def show_report(log):
    # """
    # Displays a summary of time spent per activity.
    # """
    if not log:
        print("No data yet. Start tracking first!\n")
        return
    
    print("\n======== TIME REPORT ========")
    totals = {}
    for entry in log:
        act = entry["activity"]
        totals[act] = totals.get(act, 0) + entry.get("duration_min", 0)

    for act, minutes in totals.items():
        print(f"{act:20s} -> {round(minutes, 2)} minutes")

    total_time = sum(total.values())
    print(f"\nTotal Tracked Time: {round(total_time, 2)} minutes")
    print("=============================\n")



# Step five: Run the program

if __name__ == "__main__":
    time_tracker()
    