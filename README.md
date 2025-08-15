#  Rule-based Chatbot (if-else)

A simple Python chatbot that uses **if–elif–else rules** to respond to user input.  
It’s a beginner-friendly project to understand the **basic NLP structure**.

---

##  Features
- Greets you (`hi`, `hello`, `hey`, etc.)
- Tells the **current time** and **date**
- Shares a **short joke**
- Responds to **thanks**
- Exits when you say **bye/quit/exit**
- Shows **help** for available commands

---

##  Project Structure
```
rule_chatbot/
│
├── rule_chatbot.py   # Main chatbot script
└── README.md         # Project documentation
```

---

##  How to Run
1. Install **Python 3.8+** on your system.
2. Open a terminal in this folder.
3. Run:
   ```bash
   python rule_chatbot.py
   ```
4. Start chatting! Example messages:
   - `hi`
   - `your name`
   - `help`
   - `what time is it?`
   - `what's the date today?`
   - `tell me a joke`
   - `thanks`
   - `bye`

---

##  How It Works
The chatbot follows a **basic NLP pipeline**:
1. **Input:** User types a message.
2. **Preprocessing:** Convert to lowercase, remove punctuation.
3. **Intent Detection:** `if–elif–else` checks for keywords.
4. **Response Generation:** Sends a fixed reply based on the intent.
5. **Output:** Prints the bot’s reply.

---

##  Extend the Bot
- Add more intents (weather, fun facts, small talk).
- Use regex for smarter pattern matching.
- Store user info (like name) and personalize replies.
- Replace `if–elif` with functions or dictionaries for cleaner code.

---


