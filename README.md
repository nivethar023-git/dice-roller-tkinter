# 🎲 Dice Roller

A desktop dice game built with **Python** and **Tkinter**. Roll one or two dice, race a friend in 2-player mode, and watch a live chart show how the results even out over time.

> Started as a beginner Python exercise (a console dice game) and extended into a full GUI app with animation, game modes and statistics.

## Screenshots

| Ready to roll | After a roll |
|:---:|:---:|
| <img src="screenshots/dice-start.png" width="260" alt="Dice game ready to roll"> | <img src="screenshots/dice-result.png" width="260" alt="Dice game showing the result 5"> |

## Features

- **Rolling animation:** the dice shake and flip through faces, slowing down before they land
- **3 modes:** 1 die, 2 dice, or **2 players** (take turns, first to 30 wins)
- **Live frequency chart:** shows each face's share of all rolls against the expected 16.7% line. With more rolls, the bars level out (law of large numbers)
- **Statistics:** total rolls, average, highest roll
- **Roll history** (latest 50)
- Keyboard shortcuts: `Enter` or `Space` to roll
- Dark theme UI

## Requirements

- Python 3.8+
- Tkinter (included with the standard Python installer; no extra packages needed)

## Run

```bash
git clone https://github.com/<your-username>/dice-roller-tkinter.git
cd dice-roller-tkinter
python dice_game.py
```

## How It Works

- `random.randint(1, 6)` generates each die value.
- `root.after()` schedules animation frames with a growing delay, which creates the slowing-down effect.
- Dice and the bar chart are drawn on Tkinter `Canvas` widgets (no external plotting library).
- Game state (scores, turns, face counts) lives in the `DiceGame` class.

## Tip: see the law of large numbers

Choose **1 Die** and hold `Space` for a few hundred rolls. The bars start uneven and move toward the 16.7% line.

## Future Improvements

- Dice with 4, 8, 12 and 20 sides
- Adjustable target score
- Save history and stats to a file


