# 🪨📄✂️ Distributed Rock-Paper-Scissors with AutoGen

This project demonstrates a **distributed agent system** simulating the game of **Rock-Paper-Scissors** using AutoGen’s distributed runtime and agents.

---

## ⚙️ Architecture

In a distributed setup, agents require a **runtime** running on a host.  
Our system consists of three processes:

1. **Host** (`host.py`)  
   - Runs the distributed runtime.  
   - Acts as the central hub for all agents.  

2. **Judge Task** (`judge.py`)  
   - Runs every 2 seconds.  
   - Waits until it has both players’ choices.  
   - Determines the winner, then resets the choices to `None` for the next round.  

3. **Players Task** (`players.py`)  
   - Simulates Player 1 and Player 2 making their choices.  
   - Publishes these choices to the **default topic**.  
   - The Judge agent is subscribed to this topic and receives the moves.  

---

## 🔄 Game Flow

1. **Players** publish their choices (Rock, Paper, or Scissors).  
2. **Judge** receives both choices through the topic subscription.  
3. **Judge** determines the winner.  
4. Choices are reset, and the process repeats.  

---

## 🚀 Running the System

We provide a **Makefile** for convenience:

```bash
# Start the host runtime
make host

# Run the judge process
make judge

# Run the players process
make players
