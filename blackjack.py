from __future__ import annotations

from dataclasses import dataclass
from random import randint
from typing import Final, List, Literal


Suit = Literal["Hearts", "Diamonds", "Clubs", "Spades"]
Rank = Literal["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]


@dataclass(frozen=True)
class Card:
	suit: Suit
	rank: Rank


SUITS: Final[List[Suit]] = ["Hearts", "Diamonds", "Clubs", "Spades"]
RANKS: Final[List[Rank]] = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]


def create_deck() -> List[Card]:
	deck: List[Card] = []
	for suit in SUITS:
		for rank in RANKS:
			deck.append(Card(suit=suit, rank=rank))
	return deck


def shuffle(deck: List[Card]) -> None:
	for i in range(len(deck) - 1, 0, -1):
		j: int = randint(0, i)
		deck[i], deck[j] = deck[j], deck[i]


def draw_card(deck: List[Card]) -> Card:
	if not deck:
		raise ValueError("The deck is empty.")
	return deck.pop()


def card_numeric_value(card: Card) -> int:
	if card.rank == "A":
		return 11
	if card.rank in {"J", "Q", "K"}:
		return 10
	return int(card.rank)


def hand_value(hand: List[Card]) -> int:
	total: int = sum(card_numeric_value(card) for card in hand)
	aces: int = sum(1 for card in hand if card.rank == "A")

	while total > 21 and aces > 0:
		total -= 10
		aces -= 1

	return total


def display_hand(hand: List[Card]) -> str:
	return ", ".join(f"{card.rank} of {card.suit}" for card in hand)


def dealer_play(hand: List[Card], deck: List[Card]) -> None:
	start_value: int = hand_value(hand)
	print(f"\nDealer hand: {display_hand(hand)} (Total: {start_value})")

	while hand_value(hand) < 17:
		drawn_card: Card = draw_card(deck)
		hand.append(drawn_card)
		print(f"Dealer draws: {drawn_card.rank} of {drawn_card.suit} (Total: {hand_value(hand)})")


def play_round() -> None:
	deck: List[Card] = create_deck()
	shuffle(deck)

	player_hand: List[Card] = [draw_card(deck), draw_card(deck)]
	dealer_hand: List[Card] = [draw_card(deck), draw_card(deck)]

	# Player turn
	while True:
		player_total: int = hand_value(player_hand)
		print(f"\nYour hand: {display_hand(player_hand)} (Total: {player_total})")
		print(f"Dealer shows: {dealer_hand[0].rank} of {dealer_hand[0].suit}")

		if player_total > 21:
			print("You busted! Dealer wins.")
			return

		answer: str = input("Hit or Stand? (h/s): ").strip().lower()
		if answer in {"h", "hit"}:
			player_hand.append(draw_card(deck))
			continue
		if answer in {"s", "stand"}:
			break

		print('Please answer with "h" (hit) or "s" (stand).')

	# Dealer turn
	dealer_play(dealer_hand, deck)

	player_final: int = hand_value(player_hand)
	dealer_final: int = hand_value(dealer_hand)
	print("\nFinal Hands:")
	print(f"You: {display_hand(player_hand)} (Total: {player_final})")
	print(f"Dealer: {display_hand(dealer_hand)} (Total: {dealer_final})")

	if dealer_final > 21 or player_final > dealer_final:
		print("You win!")
	elif player_final < dealer_final:
		print("Dealer wins.")
	else:
		print("Push (tie).")


def main() -> None:
	print("Welcome to Text Blackjack (Python)")
	try:
		play_round()
	except Exception as error:
		print(f"Error: {error}")


if __name__ == "__main__":
	main()
