import random
import time


def get_players():
    n = int(input("Enter number of players: "))
    names = [input(f"Enter Player {i+1} name: ") for i in range(n)]
    return n, names

def get_ticket(player_name):
    while True:
        count = int(input(f"\n{player_name}, how many numbers do you want to play with (1-5)? "))
        if 1 <= count <= 5:
            break
        print("Must be between 1 and 5")
    
    ticket = []
    while True:
        choice = input(f"{player_name}, manual or auto-generate? (m/a): ").lower()
        if choice == 'm':
            print(f"🎟 Enter {count} UNIQUE numbers (1-10)")
            while len(ticket) < count:
                num = int(input(f"Number {len(ticket)+1}: "))
                if num < 1 or num > 10:
                    print("Must be 1-10")
                elif num in ticket:
                    print("Duplicate")
                else:
                    ticket.append(num)
            break
        elif choice == 'a':
            ticket = random.sample(range(1,11), count)
            print(f"Auto ticket for {player_name}: {ticket}")
            break
        else:
            print("Enter 'm' or 'a'")
    return ticket

def show_tickets(players, names, tickets):
    print("\n Tickets Status (Only your ticket shown):")
    for i in range(players):
        if i == 0:
            print(f"{names[i]}: {tickets[i]}")
        else:
            print(f"{names[i]}: ['?', '?', '?', '?', '?']")

def manual_check_game(tickets, names):
    players = len(tickets)
    max_numbers_to_call = int(input("\nHow many numbers should be called? (max 10): "))
    numbers_pool = list(range(1, 11))
    random.shuffle(numbers_pool)
    numbers_called = numbers_pool[:max_numbers_to_call]

    matched = [[] for _ in range(players)]
    winner = False
    winner_index = -1

    print("\n Game Started!\n")

    for num in numbers_called:
        time.sleep(1)
        print(f"Number Called: {num}")

        while True:
            ans = input("Is this number on your ticket? (y/n): ").lower()
            if ans == 'y':
                if num not in matched[0]:
                    matched[0].append(num)
                break
            elif ans == 'n':
                break
            else:
                print("Enter 'y' or 'n'")


        for i in range(1, players):
            if num in tickets[i] and num not in matched[i]:
                matched[i].append(num)

        print(f"Your matched numbers so far: {matched[0]}")
        print("---------------------------")


        for i in range(players):
            if set(matched[i]) == set(tickets[i]):
                winner = True
                winner_index = i
                break

        if winner:
            break

    if winner:
        print(f"\n FULL HOUSE! Winner: {names[winner_index]} ")
        print(f" Winner's Ticket: {tickets[winner_index]}")

       
        reveal = input("Do you want to reveal other players' tickets and their matched count? (yes/no): ").lower()
        if reveal == 'yes':
            print("\n Other players' tickets and matched numbers:")
            for i in range(players):
                if i != winner_index:
                    print(f"{names[i]}: Ticket={tickets[i]}, Matched={len(matched[i])} numbers")
        else:
            print("\n Other players' tickets not revealed.")

    else:
        print("\nNo one completed full house. Game Over.")
        print(f"Your matched numbers: {matched[0]}")

        print("\nOther players' matched numbers count:")
        for i in range(1, players):
            print(f"{names[i]}: {len(matched[i])} matched numbers")
