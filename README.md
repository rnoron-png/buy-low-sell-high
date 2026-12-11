# Buy Low, Sell High

Demo video:

https://github.com/user-attachments/assets/be8e6cbf-7d45-4ec2-9da1-af79aa69d36f




CISC 121 Individual Project

Rhys Noronha, 20607263

## Description

A simple stock trading game made with Python and Gradio. You start with $1000 and a stock that costs $100. Each time you press Next Day, the price goes up or down randomly. You can buy and sell shares at any time. After 30 days, the game shows the best trade you could have made.

The best trade is found two ways: a brute force method with nested loops (465 steps) and a one pass method with one loop (30 steps). Both get the same answer, which shows the difference between O(n²) and O(n).

## Features

- Next Day button that changes the price
- Buy and Sell buttons
- Price chart with green dots for buys and red dots for sells
- Cash, shares, total value and profit shown after every move
- Error messages for bad inputs (not enough cash, not enough shares, 0 shares)
- Trade log
- Slider to change how much the price moves each day
- Results at the end of the game

## How to Run

In Google Colab:
1. Run `!pip install gradio` in the first cell
2. Paste the code from `app.py` into the next cell and run it
3. Open the gradio.live link that appears

On your computer:
1. Run `pip install -r requirements.txt`
2. Run `python app.py`
3. Open the link shown in the terminal

## Screenshots

![Game](screenshots/game.png)

![Results](screenshots/results.png)

## Lessons Learned

[Write here]

## Opportunities

[Write here]

## Wins

[Write here]
