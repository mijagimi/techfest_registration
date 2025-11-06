#techfest_registration.py
#made by Giannina Tuazon

print("Welcome to SMIT Techfest!")
print("Event organized by Ma. Giannina Mae T. Tuazon of APPDAET BTCS1")

num_participants = int(input("How many participants will register?"))

if num_participants <= 0:
    print("Invalid number of participants")
else:
    participants = []

    for i in range(num_participants):
        print(f"\nEnter details for participant {i + 1}:")
        name = input("Enter participant name: ")
        track = input("Enter chosen track: ")

        record = {"name": name, "track": track}

        participants.append(record)

    print("\nRegistered Participants:")
    for i, participant in enumerate(participants, start=1):
        print(f"{i}. {participant['name']} - {participant['track']}")

seen_names = set()
duplicates = set()

for p in participants:
    name = p["name"]
    if name in seen_names:
            duplicates.add(name)
    else:
        seen_names.add(name)

if duplicates:
    for name in duplicates:
        print(f"\nDuplicate name found!: {name}")
else:
    print("\nNo duplicate name found!")

track_summary = {}

for p in participants:
    track = p["track"]
    if track in track_summary:
        track_summary[track] += 1
    else:
        track_summary[track] = 1

print("\nParticipants per track: ")
for track, count in track_summary.items():
    print(f"{track}: {count}")