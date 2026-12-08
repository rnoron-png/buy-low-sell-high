# Buy Low, Sell High - a simple stock trading game made with Gradio
# CISC 121 - Individual Project
# Rhys Noronha
# In Google Colab, run this in its own cell first: !pip install gradio

import random
import gradio as gr
import matplotlib.pyplot as plt

STARTING_CASH = 1000
STARTING_PRICE = 100
GAME_LENGTH = 30


# Makes a new game. All the game information is kept in one dictionary.
def start_game(volatility):
    game = {
        "day": 0,
        "prices": [STARTING_PRICE],
        "cash": STARTING_CASH,
        "shares": 0,
        "volatility": volatility,
        "log": [],
        "buy_days": [],
        "sell_days": [],
    }
    return game


# Today's price is the last price in the list
def current_price(game):
    return game["prices"][-1]


# Cash plus what the shares are worth today
def total_value(game):
    return game["cash"] + game["shares"] * current_price(game)


# Brute force: try every buy day with every later sell day (nested loops, O(n^2))
def best_trade_brute_force(prices):
    best_profit = 0
    steps = 0
    for buy_day in range(len(prices)):
        for sell_day in range(buy_day + 1, len(prices)):
            steps = steps + 1
            profit = prices[sell_day] - prices[buy_day]
            if profit > best_profit:
                best_profit = profit
    return best_profit, steps


# One pass: go through the prices once, remembering the lowest price so far (one loop, O(n))
def best_trade_one_pass(prices):
    lowest_day = 0
    best_profit = 0
    best_buy = 0
    best_sell = 0
    steps = 0
    for day in range(1, len(prices)):
        steps = steps + 1
        profit = prices[day] - prices[lowest_day]
        if profit > best_profit:
            best_profit = profit
            best_buy = lowest_day
            best_sell = day
        if prices[day] < prices[lowest_day]:
            lowest_day = day
    return best_profit, best_buy, best_sell, steps


# Draws the price chart. Green dots are buys, red dots are sells.
def draw_chart(game):
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(game["prices"], color="blue", marker="o", markersize=3)
    for day in game["buy_days"]:
        ax.plot(day, game["prices"][day], "o", color="green")
    for day in game["sell_days"]:
        ax.plot(day, game["prices"][day], "o", color="red")
    ax.set_xlim(-1, GAME_LENGTH + 1)
    ax.set_xlabel("Day")
    ax.set_ylabel("Price ($)")
    ax.set_title("Stock price (green = buy, red = sell)")
    fig.tight_layout()
    plt.close(fig)
    return fig


# The text that shows the account
def account_text(game):
    profit = total_value(game) - STARTING_CASH
    text = f"**Day:** {game['day']} of {GAME_LENGTH}\n\n"
    text = text + f"**Price:** ${current_price(game):.2f}\n\n"
    text = text + f"**Cash:** ${game['cash']:.2f}\n\n"
    text = text + f"**Shares:** {game['shares']}\n\n"
    text = text + f"**Total value:** ${total_value(game):.2f}\n\n"
    text = text + f"**Profit:** ${profit:.2f}"
    return text


# The results shown at the end of the game
def results_text(game):
    prices = game["prices"]
    your_profit = total_value(game) - STARTING_CASH
    brute_profit, brute_steps = best_trade_brute_force(prices)
    best_profit, best_buy, best_sell, fast_steps = best_trade_one_pass(prices)

    text = "## Game over!\n\n"
    text = text + f"Your profit: **${your_profit:.2f}**\n\n"
    if best_profit > 0:
        text = text + (f"Best possible trade: buy on day {best_buy} at ${prices[best_buy]:.2f} "
                       f"and sell on day {best_sell} at ${prices[best_sell]:.2f} "
                       f"(${best_profit:.2f} profit per share)\n\n")
    else:
        text = text + "Best possible trade: none, the price never went up after any day.\n\n"
    text = text + "**How the computer found the best trade:**\n\n"
    text = text + f"- Brute force (nested loops, O(n²)): {brute_steps} steps\n"
    text = text + f"- One pass (one loop, O(n)): {fast_steps} steps\n"
    return text


# Every button updates the whole screen, so this function returns everything
def update_screen(game, message):
    if game["day"] == GAME_LENGTH:
        results = results_text(game)
    else:
        results = ""
    if len(game["log"]) == 0:
        log = "No trades yet."
    else:
        log = "\n".join(game["log"])
    return game, draw_chart(game), account_text(game), message, log, results


# New Game button
def new_game(volatility):
    game = start_game(volatility)
    return update_screen(game, "New game! Buy some shares or press Next Day.")


# Next Day button: moves the price up or down randomly
def next_day(game):
    if game["day"] == GAME_LENGTH:
        return update_screen(game, "The game is over. Press New Game to play again.")

    old_price = current_price(game)
    change = random.uniform(-game["volatility"], game["volatility"]) / 100
    new_price = round(old_price * (1 + change), 2)
    if new_price < 1:
        new_price = 1
    game["prices"].append(new_price)
    game["day"] = game["day"] + 1

    gain = (new_price - old_price) * game["shares"]
    if new_price >= old_price:
        message = f"Day {game['day']}: the price went up to ${new_price:.2f}."
    else:
        message = f"Day {game['day']}: the price went down to ${new_price:.2f}."
    if game["shares"] > 0:
        message = message + f" Your shares changed by ${gain:.2f}."
    if game["day"] == GAME_LENGTH:
        message = message + " That was the last day! See your results below."
    return update_screen(game, message)


# Buy button
def buy(game, amount):
    if game["day"] == GAME_LENGTH:
        return update_screen(game, "The game is over. Press New Game to play again.")
    if amount is None or amount <= 0:
        return update_screen(game, "Please enter a number of shares bigger than 0.")

    amount = int(amount)
    cost = amount * current_price(game)
    if cost > game["cash"]:
        return update_screen(game, f"Not enough cash. That costs ${cost:.2f} but you have ${game['cash']:.2f}.")

    game["cash"] = game["cash"] - cost
    game["shares"] = game["shares"] + amount
    game["buy_days"].append(game["day"])
    game["log"].append(f"Day {game['day']}: bought {amount} shares at ${current_price(game):.2f}")
    return update_screen(game, f"You bought {amount} shares for ${cost:.2f}.")


# Sell button
def sell(game, amount):
    if game["day"] == GAME_LENGTH:
        return update_screen(game, "The game is over. Press New Game to play again.")
    if amount is None or amount <= 0:
        return update_screen(game, "Please enter a number of shares bigger than 0.")

    amount = int(amount)
    if amount > game["shares"]:
        return update_screen(game, f"You only have {game['shares']} shares to sell.")

    money = amount * current_price(game)
    game["cash"] = game["cash"] + money
    game["shares"] = game["shares"] - amount
    game["sell_days"].append(game["day"])
    game["log"].append(f"Day {game['day']}: sold {amount} shares at ${current_price(game):.2f}")
    return update_screen(game, f"You sold {amount} shares for ${money:.2f}.")


# Building the layout of the app, top to bottom
with gr.Blocks(title="Buy Low, Sell High") as app:
    game_state = gr.State()

    gr.Markdown("# Buy Low, Sell High")
    gr.Markdown("You start with $1000. Press **Next Day** to move the price. "
                "Buy when you think the price is low and sell when you think it is high. "
                "After 30 days, see how you did compared to the best possible trade.")

    volatility = gr.Slider(minimum=1, maximum=10, value=5, step=1,
                           label="How much the price can move each day (%) - press New Game to use it")
    new_game_button = gr.Button("New Game")

    with gr.Row():
        chart = gr.Plot(label="Price chart")
        account = gr.Markdown()

    message = gr.Markdown()

    with gr.Row():
        shares_box = gr.Number(value=1, precision=0, label="Number of shares")
        buy_button = gr.Button("Buy", variant="primary")
        sell_button = gr.Button("Sell", variant="stop")
        next_button = gr.Button("Next Day")

    log_box = gr.Textbox(label="Trade log", lines=5, interactive=False)
    results = gr.Markdown()

    # Connecting each button to its function
    outputs = [game_state, chart, account, message, log_box, results]
    app.load(new_game, inputs=volatility, outputs=outputs)
    new_game_button.click(new_game, inputs=volatility, outputs=outputs)
    next_button.click(next_day, inputs=game_state, outputs=outputs)
    buy_button.click(buy, inputs=[game_state, shares_box], outputs=outputs)
    sell_button.click(sell, inputs=[game_state, shares_box], outputs=outputs)

app.launch()
