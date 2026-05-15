'''
Jacob Haslam
IS 303 - A03

Workout Log
This program collects workout data and then produces fitness statistics.

Inputs:
- Number of sessions (Integer)
- Session Name (string)
- Exercise Type (string)
- Duration (integer)
- Calories (integer)

Processes:
- Collect session data into a list of dictionaries
- Calculate total calories and average duration (accumulator)
- Find the longest workout (min/max)
- Filter through and find sessions of a certain type (Cardio)

Outputs:
- A list of all of the sessions and their details
- Total calories burned
- Average workout duration
- The longest workout session
- List of cardio sessions

'''

# Inputs: 
Num_sessions = int(input("How many workout sessions would you like to log? "))
Session_log = []

# Using a for loop to collect the data
for number in range(Num_sessions):
    print(f"Session {number + 1}:")
    Name = input("Enter Session Name or Date: ").title()
    Workout_type = input("Enter Exercise Type: ").title()
    Duration = int(input("Enter Duration (minutes): "))
    Calories = int(input("Enter Calories Burned: "))

    # Store data in dictionary and append to a list
    Session_log.append({"name": Name, "type": Workout_type, "duration": Duration, "calories": Calories})

# Process:
# Im going to start with accumulator first for calories and duration
Total_calories = 0
Total_duration = 0
for session in Session_log:
    Total_calories += session["calories"]
    Total_duration += session["duration"]

Average_duration = Total_duration / Num_sessions

# Min/Max to find the longest workout session
Longest_workout = Session_log[0]
for session in Session_log:
    if session["duration"] > Longest_workout["duration"]:
        Longest_workout = session

# Filter pattern for Cardio sessions
Cardio_sessions = []
Filter_target = "Cardio"
for session in Session_log:
    if session["type"] == Filter_target:
        Cardio_sessions.append(session["name"])

# Outputs:
print("\n" + "-" * 30 + "\n")
print("Workout Log Summary:")
print("\n" + "-" * 30 + "\n")

# Display all of the records
for session in Session_log:
    print(f"{session['name']}: {session['type']} | {session['duration']} min | {session['calories']} cal")

print("\n" + "-" * 30 + "\n")

# Now we display the stats
print(f"Total Calories Burned: {Total_calories}")
print(f"Average Workout Duration: {Average_duration:.2f} minutes")
print(f"Longest Workout: {Longest_workout['name']} at {Longest_workout['duration']} minutes. Nice!")

print(f"\nSessions matching '{Filter_target}':")
if Cardio_sessions:
    for item in Cardio_sessions:
        print(f"- {item}")
else:
    print("- No sessions found.")

print("\n" + "-" * 30 + "\n")