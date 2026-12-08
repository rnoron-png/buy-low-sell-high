# Buy Low, Sell High

**Demo video:** [PASTE VIDEO LINK HERE]

A simple stock trading game made with Python and Gradio for the CISC 121 Individual Project.

Rhys Noronha · Student #20607263

![The game](screenshots/game.png)

## Project description

You start with $1000 and one stock that costs $100. Every time you press **Next Day**, the price moves up or down by a random amount. You can buy and sell shares at any time, and your account updates right away. After 30 days the game ends and shows the best trade you could have made, and how the computer found it.

The goal is to show that "buy low, sell high" is easy to say but hard to do, and to show two ways a program can search a list of prices for the best trade.

## Features

- **Next Day** button that moves the price randomly
- **Buy** and **Sell** buttons with a box for the number of shares
- Price chart that updates every day, with green dots for buys and red dots for sells
- Account panel showing day, price, cash, shares, total value and profit
- A message after every action explaining what happened
- Error messages instead of crashes (not enough cash, not enough shares, 0 or negative shares)
- Trade log listing every buy and sell
- Slider to choose how much the price can move each day
- End-of-game results: your profit, the best possible trade, and the number of steps two different algorithms took to find it

## How to run it

**In Google Colab**

1. In the first cell, run `!pip install gradio`
2. Paste all of `app.py` into the next cell and run it
3. The game appears under the cell

**On your computer**

```
pip install -r requirements.txt
python app.py
```

Then open the link shown in the terminal (usually http://127.0.0.1:7860).

## How the best trade is found

When the game ends, the program looks through the list of 31 prices (day 0 to day 30) for the buy day and later sell day with the biggest profit. It does this two ways:

- **Brute force (nested loops, O(n²)):** tries every buy day with every later sell day. That is 465 steps.
- **One pass (one loop, O(n)):** goes through the list once, remembering the lowest price so far, and checks how much you would make selling on each day. That is 30 steps.

Both always find the same answer, but the one-pass version does much less work.

## Python concepts used

- **Lists:** price history, trade log, buy and sell days
- **Dictionary:** stores the game (day, cash, shares, prices)
- **Functions:** one for each button, plus functions for the chart, account and results
- **Conditionals:** checking if a trade is allowed and if the game is over
- **Loops:** the two best-trade algorithms and the chart dots
- **random module:** the daily price moves

## Lessons learned

[Write in your own words. Ideas: how gr.State keeps the game between button clicks, testing bad inputs, what the step counts showed you about O(n) vs O(n²).]

## Opportunities

[Write in your own words. Ideas: more than one stock, real stock prices, news events that move the price, a high score.]

## Wins

[Write in your own words. Ideas: the game never crashes on bad input, the results connect the game to the algorithms from class.]
