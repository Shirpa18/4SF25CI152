import random

suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

deck = [(rank, suit) for suit in suits for rank in ranks]

random.shuffle(deck)

while True:
    try:
        n = int(input("Enter number of players: "))

        if n > 0 and 52 % n == 0:
            break

        print("Enter 1, 2, 4, 13, 26 or 52.")

    except:
        print("Enter a number only.")

cards = 52 // n
players = []

for i in range(n):
    players.append(deck[i * cards:(i + 1) * cards])

# Score of each player
score = [0] * n

for r in range(cards):

    print("\nRound", r + 1)

    for i in range(n):
        card = random.choice(players[i])
        players[i].remove(card)

        print("Player", i + 1, ":", card[0], "of", card[1])

    while True:
        try:
            w = int(input("Who won this round? "))

            if w >= 1 and w <= n:
                score[w - 1] = score[w - 1] + 1
                break

            print("Invalid player number.")

        except:
            print("Enter a number.")

print("\nFinal Scores")

for i in range(n):
    print("Player", i + 1, ":", score[i])

winner = score.index(max(score))

print("\nOverall Winner: Player", winner + 1)