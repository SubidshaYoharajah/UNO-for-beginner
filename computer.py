import random
import logic
import cards
import deck
import game_statistics

def choose_computer_color(computer_hand):
    hand_colors = []
    for card in computer_hand:
        hand_colors.append(card["color"])

# Start with red as the default. Switch only when another color appears more often.
    best_color = "red"
    for color in cards.colors[:4]:
        if hand_colors.count(color) > hand_colors.count(best_color):
            best_color = color
    
    return best_color


def computer_turn(game):
    if game.get("winner") or game ["current_player"] != "computer":
        return

    computer_hand = game["computer_hand"]
    top_card = game["discard_pile"][-1]

    playable_cards = []

    for card in computer_hand:
        if logic.is_valid_play(card, top_card):
            playable_cards.append(card)

# If no card can be played, try to draw one. Pass the turn if drawing or playing it is impossible.
    if len(playable_cards) == 0:
        if len(game["deck"]) == 0:
            deck.refill_deck(game)
        if len(game["deck"]) == 0:
            print("Draw pile is empty")
            game["current_player"] = "human"
            return None

        drawn_card = game["deck"].pop()
        computer_hand.append(drawn_card)

        print("Computer draws a card")

        if logic.is_valid_play(drawn_card, top_card):
            playable_cards.append(drawn_card)
        else:
            print("Computer cannot play")
            game["current_player"] = "human"
            return None

    chosen_card = random.choice(playable_cards)
    computer_hand.remove(chosen_card)
    # Copy the card so setting a Wild's active color only changes the card placed on the discard pile.
    played_card = chosen_card.copy()

    # Choose the color that appears most often in the computer's remaining hand.
    if played_card["value"] == "Wild":
        played_card["color"] = choose_computer_color(computer_hand)

    game["discard_pile"].append(played_card)
    print(f"Computer plays {played_card['name']}")

    if logic.check_winner(computer_hand):
        game["winner"] = "Computer"
        game_statistics.update_statistics("Computer")
        return played_card

    draw_count, skip_turn = logic.get_action_effect(played_card)
    for _ in range(draw_count):
        deck.refill_deck(game)
        if not game["deck"]:
            break
        game["player_hand"].append(game["deck"].pop())

# When the human skips a turn, leave the computer as the current player.
    if skip_turn:
        print("Human skips their turn")
    else:
        game["current_player"] = "human"

    return played_card




