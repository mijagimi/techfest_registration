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