'''
Cards: Ace,2,3,4,5,6,7,8,9,10,J,Q,K
The number cards (2-10) are worth their face value,
The face cards are worth 10, the Ace can be worth 1 or 11.

You are dealt 2 cards and the dealer is dealt 2 cards (one face up and one face down)
You decide what to do with your hand, the dealer then reveals hidden card

Your options:
Hit: Take another card
Stand: Take no more cards
Double Down: Double your bet, take one more card and then stand
Split: If your first two cards are the same, you can split them into two separate hands and play each hand separately
-----> You place an additional bet equalt to your original bet
-----> Your two identical cards are separated and gives one card to first hand
-----> The same is done for the second hand
-----> You play the first hand as normal, then the second hand as normal
-----> You can only split again up to 3 times (creating a total of 4 hands)
-----> Aces cannot be split
Surrender: Quit and get half of your bet back (only works for first hand)

In order for the house to have an edge they hit >=16 and stand 17+
Make this deck have 52 cards
'''
import random
cards = ['Ace of Hearts','Ace of Diamonds','Ace of Spades','Ace of Clover',
            '2 of Hearts','2 of Diamonds','2 of Spades','2 of Clover',
            '3 of Hearts','3 of Diamonds','3 of Spades','3 of Clover',
            '4 of Hearts','4 of Diamonds','4 of Spades','4 of Clover',
            '5 of Hearts','5 of Diamonds','5 of Spades','5 of Clover',
            '6 of Hearts','6 of Diamonds','6 of Spades','6 of Clover',
            '7 of Hearts','7 of Diamonds','7 of Spades','7 of Clover',
            '8 of Hearts','8 of Diamonds','8 of Spades','8 of Clover',
            '9 of Hearts','9 of Diamonds','9 of Spades','9 of Clover',
            '10 of Hearts','10 of Diamonds','10 of Spades','10 of Clover',
            'Jack of Hearts','Jack of Diamonds','Jack of Spades','Jack of Clover',
            'Queen of Hearts','Queen of Diamonds','Queen of Spades','Queen of Clover',
            'King of Hearts','King of Diamonds','King of Spades','King of Clover',]

def hitMethod(uCard1, uCard2, dCard1, dCard2,uScore,dScore,bet):
    print("\n-----------------HIT-----------------")
    newCard = random.randint(0,51)
    newCard = cards[newCard]
    if newCard[0] == 'J' or newCard[0] == 'Q' or newCard[0] == 'K':
        uScore +=10
    elif newCard[0] == '1' and newCard[1] == '0':
        uScore+= 10
    elif newCard[0].isdigit():
        uScore += int(newCard[0])
    elif newCard[0].isdigit() == False:
        if (uScore + 11) > 21:
            uScore +=1
        else:
            uScore +=11
    print(f"Your received the {newCard} card")
    print(f"Your score is {uScore}, the dealer's score is {dScore}")
    if uScore < 21:
        choice = input("Choose to Hit or Stand: ")
        if choice.lower() == 'hit':
            hitMethod(uScore,dScore,bet)
        elif choice.lower() == 'stand':
            standMethod(uCard1, uCard2, dCard1, dCard2,uScore,dScore)
            return
    if uScore > 21:
        print("You lose")
    elif uScore > dScore:
        returnedValue = 2*bet
        print(f"You win {returnedValue}")
    elif uScore == dScore:
        print(f"Push! You get your bet of {bet} back")
    else:
        print("You lose")

def standMethod(uCard1, uCard2, dCard1, dCard2,uScore,dScore,bet):
    print("\n-----------------STAND-----------------")
    print(f"Your cards are {uCard1} and {uCard2}")
    print(f"The dealer's cards are {dCard1} and {dCard2}")
    if dCard2[0] == 'J' or dCard2[0] == 'Q' or dCard2[0] == 'K':
        dScore +=10
    elif dCard2[0] == '1' and dCard2[1] == '0':
        dScore+= 10
    elif dCard2[0].isdigit():
        dScore += int(dCard2[0])
    elif dCard2[0].isdigit() == False:
        if (dScore +11) > 21:
            dScore+=1
        else:
            dScore+=11

    print(f"Your score is {uScore}, the dealer's score is {dScore}")
    if uScore > 21:
        print("You lose")
    elif uScore > dScore:
        print("You win")
    elif uScore == dScore:
        print(f"Push! You get your bet of {bet} back")
    else:
        print("You lose")

def doubleDownMethod(uCard1, uCard2, dCard1, dCard2,uScore,dScore,bet):
    bet = 2*bet
    hitMethod(uScore,dScore,bet)

def calculateScore(hand):
    score = 0
    aces = 0
    for card in hand:
        rank = card.split()[0]
        if rank in ('Jack', 'Queen', 'King'):
            score += 10
        elif rank == '10':
            score += 10
        elif rank == 'Ace':
            aces += 1
        else:
            score += int(rank)
    for _ in range(aces):
        if score + 11 <= 21:
            score += 11
        else:
            score += 1
    return score

def splitMethod(uCard1, uCard2, dCard1, dCard2, uScore, dScore, bet, splitCount=0):
    if uCard1.split()[0] != uCard2.split()[0]:
        print("You can't split these cards!")
        return 0
    if uCard1.split()[0] == 'Ace':
        print("You can't split Aces!")
        return 0

    print("\n-----------------SPLIT-----------------")
    print(f"Splitting {uCard1} and {uCard2}")

    hand1 = [uCard1, cards[random.randint(0, 51)]]
    hand2 = [uCard2, cards[random.randint(0, 51)]]

    total_winnings = 0

    for i, hand in enumerate([hand1, hand2]):
        print(f"\n--- Playing Hand {i+1}: {hand[0]} and {hand[1]} ---")
        handScore = calculateScore(hand)
        print(f"Hand {i+1} score: {handScore}")

        #Check if this hand can be re-split
        if hand[0].split()[0] == hand[1].split()[0] and splitCount < 3:
            choice = input("These cards can be split again! Split, Hit, or Stand? ").lower()
            if choice == 'split':
                total_winnings += splitMethod(hand[0], hand[1], dCard1, dCard2, handScore, dScore, bet, splitCount+1)
                continue

        #Play out the hand
        while handScore < 21:
            choice = input("Hit or Stand? ").lower()
            if choice == 'hit':
                newCard = cards[random.randint(0, 51)]
                hand.append(newCard)
                handScore = calculateScore(hand)
                print(f"Received {newCard}, hand score: {handScore}")
                if handScore > 21:
                    print(f"Hand {i+1} busts!")
                    break
            elif choice == 'stand':
                break

        #Compare hand against dealer
        if handScore > 21:
            print(f"Hand {i+1}: You lose ${bet}")
            total_winnings -= bet
        elif handScore > dScore:
            print(f"Hand {i+1}: You win ${bet}!")
            total_winnings += bet
        elif handScore == dScore:
            print(f"Hand {i+1}: Push — bet returned")
        else:
            print(f"Hand {i+1}: You lose ${bet}")
            total_winnings -= bet

    print(f"\nSplit result: ", end="")
    if total_winnings > 0:
        print(f"You won ${total_winnings} across both hands!")
    elif total_winnings < 0:
        print(f"You lost ${abs(total_winnings)} across both hands.")
    else:
        print("You broke even.")

    return total_winnings

def surrenderMethod(bet):
    returned = 0.5 * bet
    print(f"You have surrendered, you will receive {returned}")

def main():
    uScore = 0
    dScore = 0

    uCard1 = random.randint(0,51)
    uCard2 = random.randint(0,51)

    dCard1 = random.randint(0,51)
    dCard2 = random.randint(0,51)

    bet = 1
    while bet != 0:
        bet = int(input("Please make a bet:"))
        if bet < 0:
            print("Invalid bet, try again")
            continue
        elif bet == 0:
            print("Exiting program")
            quit()
        elif bet >0:
            break

    uCard1 = cards[uCard1]
    uCard2 = cards[uCard2]
    dCard1 = cards[dCard1]
    dCard2 = cards[dCard2]

    if uCard1[0] == 'J' or uCard1[0] == 'Q' or uCard1[0] == 'K':
        uScore +=10
    elif uCard1[0] == '1' and uCard1[1] == '0':
        uScore+= 10
    elif uCard1[0].isdigit():
        uScore += int(uCard1[0])
    elif uCard1[0].isdigit() == False:
        if (uScore + 11) > 21:
            uScore +=1
        else:
            uScore +=11
        

    if uCard2[0] == 'J' or uCard2[0] == 'Q' or uCard2[0] == 'K':
        uScore +=10
    elif uCard2[0] == '1' and uCard2[1] == '0':
        uScore+= 10
    elif uCard2[0].isdigit():
        uScore += int(uCard2[0])
    elif uCard2[0].isdigit() == False:
        if (uScore +11) > 21:
            uScore+=1
        else:
            uScore +=11
        

    if dCard1[0] == 'J' or dCard1[0] == 'Q' or dCard1[0] == 'K':
        dScore +=10
    elif dCard1[0] == '1' and dCard1[1] == '0':
        dScore+= 10
    elif dCard1[0].isdigit():
        dScore += int(dCard1[0])
    elif dCard1[0].isdigit() == False:
        if (dScore +11) > 21:
            dScore+=11
        else:
            dScore+=11

    print(f"Your cards are {uCard1} and {uCard2}")
    print(f"The dealer's first card is {dCard1}")
    print(f"Your score is {uScore} and the dealer's score for the first card is {dScore}")
    choice = input("Choose to Hit, Stand, Double Down, Split or Surrender: ")
    if choice.lower() == 'hit':
        hitMethod(uCard1, uCard2, dCard1, dCard2,uScore,dScore,bet)

    elif choice.lower() == 'stand':
        standMethod(uCard1, uCard2, dCard1, dCard2,uScore,dScore,bet)

    elif choice.lower() == 'double down':
        doubleDownMethod(uCard1, uCard2, dCard1, dCard2,uScore,dScore,bet)

    elif choice.lower() == 'split':
        splitMethod(uCard1, uCard2, dCard1, dCard2,uScore,dScore,bet)

    elif choice.lower() == 'surrender':
        surrenderMethod(bet)

main()