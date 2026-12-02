def trading():
    numTrade = 0
    while numTrade < 1 or numTrade > 4:
        numTrade = int(input("How much? (1-4): "))
    return numTrade

def printHands():
    print("\n" + "-" * 25)
    print(f"player1: {hand1}    {hand2}")
    print(f"player2: {hand3}    {hand4}")
    print("-" * 25 + "\n")

print("lets play chopsticks")
hand1 = 1
hand2 = 1
hand3 = 1
hand4 = 1

printHands()

# Keep playing
while (hand1 > 0 or hand2 > 0) and (hand3 > 0 or hand4 > 0):
    
    #Player1 turn
    print("Player 1's turn")
    player1 = int(input("combine(1) or hit(2): "))
  
    if player1 == 1:
        handType = int(input("what hand do you want to take from(1,2): "))
        numTrade = trading()

        while (handType == 1 and numTrade > hand1) or (handType == 2 and numTrade > hand2):
            print("that doesn't work! Try something else.")
            numTrade = trading()

        if handType == 1:
            hand1 = hand1 - numTrade
            hand2 = hand2 + numTrade
        elif handType == 2:
            hand2 = hand2 - numTrade
            hand1 = hand1 + numTrade

    elif player1 == 2:
        chosenHand = input("what hand would you like to use(l,r): ")
        handHit = input("Would you like to hit the left hand or right hand(l,r): ")
        
        if handHit == "l":
            if chosenHand == "l":
                hand3 = hand3 + hand1
            elif chosenHand == "r":
                hand3 = hand3 + hand2
        elif handHit == "r":
            if chosenHand == "l":
                hand4 = hand4 + hand1
            elif chosenHand == "r":
                hand4 = hand4 + hand2

    # Rollover rule
    hand1 = hand1 % 5
    hand2 = hand2 % 5
    hand3 = hand3 % 5
    hand4 = hand4 % 5

    printHands()

    # Stop
    if hand3 == 0 and hand4 == 0:
        break

    # Player 2 turn
    print("Player 2's turn")
    player2 = int(input("combine(1) or hit(2): "))
  
    if player2 == 1:
        handType = int(input("what hand do you want to take from(1,2): "))
        numTrade = trading()

        while (handType == 1 and numTrade > hand3) or (handType == 2 and numTrade > hand4):
            print("that doesn't work! Try something else.")
            numTrade = trading()

        if handType == 1:
            hand3 = hand3 - numTrade
            hand4 = hand4 + numTrade
        elif handType == 2:
            hand4 = hand4 - numTrade
            hand3 = hand3 + numTrade

    elif player2 == 2:
        chosenHand = input("what hand would you like to use(l,r): ")
        handHit = input("Would you like to hit the left hand or right hand(l,r): ")
        
        if handHit == "l":
            if chosenHand == "l":
                hand1 = hand1 + hand3
            elif chosenHand == "r":
                hand1 = hand1 + hand4
        elif handHit == "r":
            if chosenHand == "l":
                hand2 = hand2 + hand3
            elif chosenHand == "r":
                hand2 = hand2 + hand4

    # Rollover rule
    hand1 = hand1 % 5
    hand2 = hand2 % 5
    hand3 = hand3 % 5
    hand4 = hand4 % 5

    printHands()

# Game Over
if hand1 == 0 and hand2 == 0:
    print("Player 2 wins!")
else:
    print("Player 1 wins!")
