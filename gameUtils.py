######################################
"""
Creado por Kevinne

Simple juego de cartas 21. Dealer contra ti.
"♠", "♣", "♥", "♦"

"""
######################################
import random
from flask import session

def checkPts(cards):
    """
    Recuenta las cartas y devuelve los puntos. También devuelve la recomendación de qué hacer, ya no solo para orientar al jugador, si no para programar al dealer.

    Returns: int pts, str recom 
        
    """

    points = 0
    numAces = 0
    recomendation = "hit"

    for i,card in enumerate(cards):
        if card[0] not in [1,11,12]:
            points += card[0]
        elif card[0] in [11,12]:
            points += 10
        elif card[0] == 1:
            numAces += 1
            points += 11
    while points > 21 and numAces > 0:
            points-=10
            numAces -= 1

    if points >= 18:
        recomendation = "stand"
    elif points >= 16 and numAces == 0:
        recomendation = "stand"
    return points, recomendation

def createDeck():
    """
    Crea un nuevo mazo para jugar.
     - returns: una lista con las cartas
    """
    deck = []
    for i in range(1,49):
        if i > 0  and i <= 12:
            deck.append((i,"♠"))
        elif i > 12 and i <= 24:
            deck.append((i-12,"♥"))
        elif i > 24 and i <= 36:
            deck.append((i-24,"♦"))
        elif i > 36 and i <= 48:
            deck.append((i-36,"♣"))
    return deck

def getCard(deck):
    return deck.pop(random.randint(0,len(deck)-1))


def defeat() -> None:
    session["total"] += 1
    session["lost"] += 1
    session["resolution"] = "LOST"
    session["ended"] = True

def win() -> None:
    session["total"] += 1
    session["won"] += 1
    session["resolution"] = "WON"
    session["ended"] = True

def decideMessage() -> str:    
    if session["resolution"] == "LOST":
        message = "PERDISTE"
    elif session["resolution"] == "WON":
        message = "GANASTE"
    elif session["resolution"] == "NONE":
        message = "EMPATE"
    else:
        message = "jeje, no funciona"
    return message

def checkResult(crupierPoints:int,playerPoints:int) -> None:
    """
    Comprueba si se ha ganado, perdido o si hay un empate.
    
    """
    if playerPoints > 21:
        defeat()
    elif crupierPoints > 21:
        win()
    elif playerPoints < crupierPoints:
        defeat()
    elif crupierPoints < playerPoints:
        win()
    else:
        session["total"] += 1
        session["resolution"] = "NONE"

    return None

def newGame() -> None:
    """
    Inicia una nueva partida. No reestablece ni las victorias, ni las derrotas, ni el total.
    """
    deck = createDeck()
    playerHand = []
    crupierHand = []
    for i in range(2):
        playerHand.append(getCard(deck))
        crupierHand.append(getCard(deck))

    session["deck"] = deck
    session["player"] = playerHand
    session["crupier"] = crupierHand
    session["ended"] = False
    session["lastCardPlayer"] = 0
    session["lastCardCrupier"] = 0
    session["lastEnded"] = False

    session["exported"] = False
    session["resolution"] = ""
    session.modified = True
