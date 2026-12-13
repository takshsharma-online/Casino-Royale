
from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Optional

from cards_value import Card, Rank, Suit, HandValue, hand_value


@dataclass(frozen=True)
class Deal:
    """One card in the opening deal sequence."""

    hand: str       # "player" or "dealer"
    card: Card
    hidden: bool = False


class BlackjackGame:
    """A simple single-deck game of Blackjack.

    Rules used here:
    - Aces count as 11 unless that would make the hand bust, then they count as 1.
    - Jacks, Queens, Kings and Tens count as 10.
    - The dealer stands on every 17, including a soft 17.
    - A natural Blackjack is an Ace plus a ten-value card in the first two cards.
    - A tie is a push.  This version has no betting or chip balance yet.
    """

    READY = "ready"
    PLAYER_TURN = "player_turn"
    DEALER_TURN = "dealer_turn"
    FINISHED = "finished"

    WIN = "WIN"
    LOSE = "LOSE"
    PUSH = "PUSH"
    BUST = "BUST"

    def __init__(self) -> None:
        self.deck: list[Card] = []
        self.player_hand: list[Card] = []
        self.dealer_hand: list[Card] = []
        self.state = self.READY
        self.result: Optional[str] = None

    @property
    def player_value(self) -> HandValue:
        return hand_value(self.player_hand)

    @property
    def dealer_value(self) -> HandValue:
        return hand_value(self.dealer_hand)

    def start_round(self) -> list[Deal]:
        """Shuffle a fresh deck, deal two cards to each hand, and return the UI deal order."""
        self.deck = [Card(rank, suit) for suit in Suit for rank in Rank]
        random.shuffle(self.deck)

        self.player_hand = []
        self.dealer_hand = []
        self.result = None
        self.state = self.PLAYER_TURN

        opening_deals = [
            Deal("player", self._draw()),
            Deal("dealer", self._draw()),
            Deal("player", self._draw()),
            Deal("dealer", self._draw(), hidden=True),
        ]

        # Keep the model hands in exactly the same order as the deal animation.
        for deal in opening_deals:
            if deal.hand == "player":
                self.player_hand.append(deal.card)
            else:
                self.dealer_hand.append(deal.card)

        self._check_natural_blackjack()
        return opening_deals

    def hit(self) -> Card:
        """Give the player one card.  A bust ends the round immediately."""
        self._require_player_turn()

        card = self._draw()
        self.player_hand.append(card)

        if self.player_value.is_bust:
            self.result = self.BUST
            self.state = self.FINISHED

        return card

    def stand(self) -> list[Card]:
        """Finish the player's turn, play the dealer hand, and return dealer's new cards."""
        self._require_player_turn()

        self.state = self.DEALER_TURN
        new_dealer_cards: list[Card] = []

        # Dealer stands on 17 or higher (including soft 17).
        while self.dealer_value.total < 17:
            card = self._draw()
            self.dealer_hand.append(card)
            new_dealer_cards.append(card)

        self._compare_hands()
        self.state = self.FINISHED
        return new_dealer_cards

    def _draw(self) -> Card:
        """Draw from the shuffled deck, reshuffling if it is unexpectedly empty."""
        if not self.deck:
            self.deck = [Card(rank, suit) for suit in Suit for rank in Rank]
            random.shuffle(self.deck)
        return self.deck.pop()

    def _require_player_turn(self) -> None:
        if self.state != self.PLAYER_TURN:
            raise RuntimeError("It is not the player's turn.")

    def _check_natural_blackjack(self) -> None:
        player_blackjack = self.player_value.is_blackjack
        dealer_blackjack = self.dealer_value.is_blackjack

        if player_blackjack and dealer_blackjack:
            self.result = self.PUSH
        elif player_blackjack:
            self.result = self.WIN
        elif dealer_blackjack:
            self.result = self.LOSE

        if self.result is not None:
            self.state = self.FINISHED

    def _compare_hands(self) -> None:
        player_total = self.player_value.total
        dealer_total = self.dealer_value.total

        if dealer_total > 21 or player_total > dealer_total:
            self.result = self.WIN
        elif player_total < dealer_total:
            self.result = self.LOSE
        else:
            self.result = self.PUSH


__all__ = ["BlackjackGame", "Deal"]
