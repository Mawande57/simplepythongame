# Dungeon Escape Game

## Overview

This is a **text-based dungeon escape survival game** written in Python. The player wakes up in a dark dungeon room and must make choices to survive, collect items, and find a way to escape.

---

## How to Play

1. Run the script in any Python environment
2. Enter your name when prompted
3. Choose actions by entering numbers from the menu options
4. Survive the dungeon, collect treasure, and find an escape route

---

## Game Mechanics

### Starting Stats

| Attribute | Starting Value |
|-----------|---------------|
| Health | 100 |
| Gold | 0 |
| Score | 0 |
| Weapons | Fists |
| Inventory | Sword, Torch |

### Main Menu Options

| Choice | Action |
|--------|--------|
| 1 | Go to Wooden Door |
| 2 | Go to Iron Door |
| 3 | Check Player Status |
| 4 | Check Backpack |
| 5 | Quit Game |

---

## Room Encounters

### Wooden Door

A **goblin jumps out**! You have three options:

| Option | Action | Possible Outcomes |
|--------|--------|-----------------|
| 1 - Fight | Battle the goblin | Win the game (defeat goblin), Find Gold (+1 gold, +1 score), Find Final Key and escape, or Lose 20 health |
| 2 - Run | Try to escape | Escape back to main room (-20 health), or Get caught by goblin (GAME OVER) |
| 3 - Talk | Attempt diplomacy | Goblin laughs at you, return to main room (+1 score) |

### Iron Door

Random encounters behind the iron door:

| Encounter | Description |
|-----------|-------------|
| Treasure Box | Choose to open or leave. May contain: Keypad Unlocker, Knife, or nothing |
| Trap | Instant GAME OVER |
| Bomb | Choose to collect it or leave it |
| Special Door | Choose to open it (instant win) or ignore it |

---

## Win Conditions

- Defeat the goblin in combat
- Find the Final Key during a fight
- Open the Special Door behind the iron door

## Lose Conditions

- Health reaches 0 (from fighting or running)
- Get caught by the goblin while running
- Fall into a trap behind the iron door
- Choose to quit

---

## Key Features

- Randomized outcomes — No two playthroughs are exactly the same
- Inventory system — Collect weapons and items
- Health management — Risk vs. reward decisions
- Score tracking — Earn points through exploration and diplomacy

---

## File Structure

**No external dependencies** — Uses only Python built-in libraries (`time`, `random`)

---

## LinkedIn Posting Advice

### Yes, it is worth posting! Here is why:

| Pro | Why It Matters |
|-----|---------------|
| Beginner-friendly | Shows you understand core Python concepts |
| Self-contained | Demonstrates you can build a complete project from scratch |
| Interactive | It is a playable game, not just a script |
| Portfolio piece | Proves you can handle: loops, conditionals, dictionaries, functions, user input, and randomization |

### How to Frame It for LinkedIn

Do not just post the code. Instead, highlight:

> "Built my first interactive Python game! A dungeon escape text adventure featuring randomized encounters, inventory management, and multiple win/lose conditions. Great exercise in control flow, data structures, and user input handling. #Python #GameDev #LearningInPublic"

### Suggested Improvements Before Posting

| Improvement | Why |
|-------------|-----|
| Fix typos in output strings | "Congtrattssss", "cuaght", "hear" — polish matters |
| Add a README.md file | Shows professionalism |
| Add comments to the code | Makes it easier for others to learn from |
| Add input validation loops | Instead of time.sleep(4), let the player press Enter to continue |
| Track high scores | Adds replayability |
| Add more rooms/enemies | Shows scalability |

### Bottom Line

It is **not too small** for LinkedIn — especially if you are early in your coding journey. The coding community values **learning in public**. A simple, working game is far more impressive than an unfinished ambitious project. Just clean it up a bit first!
