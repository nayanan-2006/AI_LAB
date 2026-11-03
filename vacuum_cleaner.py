
def vacuum_agent(location, status_A, status_B):
    if location == 'A' and status_A == 'Dirty':
        return 'SUCK'
    elif location == 'B' and status_B == 'Dirty':
        return 'SUCK'
    elif status_A == 'Dirty':
        return 'LEFT'
    elif status_B == 'Dirty':
        return 'RIGHT'
    else:
        return 'NO-OP'


def vacuum_simulation(location, status_A, status_B):
    print("\nInitial Environment:")
    print("Location:", location)
    print("Status A:", status_A)
    print("Status B:", status_B)

    while True:
        action = vacuum_agent(location, status_A, status_B)

        if action == 'NO-OP':
            break

        if action == 'SUCK' and location == 'A':
            status_A = 'Clean'
        elif action == 'SUCK' and location == 'B':
            status_B = 'Clean'
        elif action == 'LEFT':
            location = 'A'
        elif action == 'RIGHT':
            location = 'B'

        print("\nAction:", action)
        print("Location:", location)
        print("Status A:", status_A)
        print("Status B:", status_B)

    print("\nFinal Environment:")
    print("Final Location:", location)
    print("Final Status A:", status_A)
    print("Final Status B:", status_B)


# User input
location = input("Enter initial location (A/B): ").strip().upper()
status_A = input("Enter status of Room A (Clean/Dirty): ").strip().capitalize()
status_B = input("Enter status of Room B (Clean/Dirty): ").strip().capitalize()

# Validate input
if location not in ['A', 'B'] or status_A not in ['Clean', 'Dirty'] or status_B not in ['Clean', 'Dirty']:
    print("Invalid input! Enter A/B for location and Clean/Dirty for room status.")
else:
    vacuum_simulation(location, status_A, status_B)
