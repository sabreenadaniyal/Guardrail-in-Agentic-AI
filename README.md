# 🛡️ Guardrail in Agentic AI

This repository contains my **Guardrail assignments** implemented in **Agentic AI** using Python.  
A *guardrail* is a set of rules or boundaries that ensure an AI agent behaves safely and according to requirements.  
In this project, I’ve implemented **three different guardrail scenarios** to demonstrate how AI agents can be controlled and restricted in real-world applications.

---

## 📚 **What Are Guardrails in AI?**
In AI systems, guardrails act as **rules or constraints** that prevent an AI from:
- Producing harmful or undesired outputs
- Breaking safety, ethical, or operational boundaries
- Ignoring specific requirements given by a human or system

For example:
- If a chatbot is told **not to share private data**, a guardrail enforces it.
- If a recommendation system should **only show specific products**, a guardrail ensures compliance.

---

## 🏗 **Project Scenarios Implemented**

### 1️⃣ Class Timing Guardrail ⏰
- **Goal:** Ensure students arrive for class *only at the correct scheduled time*.
- **How it works:** If the student is early or late, the AI will respond accordingly and not allow entry.

### 2️⃣ Father Guardrail 👨‍👦
- **Goal:** Allow the child to go outside *only if the weather is good*.
- **How it works:** Uses a condition check — if the weather is bad, the AI gracefully denies permission.

### 3️⃣ Gatekeeper Guardrail 🚪
- **Goal:** Prevent students from *other schools* from entering.
- **How it works:** Compares the student’s school name with the allowed school before granting access.

---

## 📂 **Project Structure**

---

├── class_timing.py # Class timing guardrail code
├── father.py # Father guardrail code
├── gatekeeper.py # Gate keeper guardrail code
├── requirements.txt # Required dependencies
└── README.md # Project description

---

## ⚙️ **Technologies Used**
- **Python 3.11+** 🐍
- **OpenAI Agents Framework** 🤖
- **dotenv** – For environment variable handling
- **Guardrail Implementation** – Custom logic for AI restrictions

---

## 🚀 **How to Run the Project**
Follow these steps to run the guardrail assignments locally:

### 1️⃣ Clone the repository
git clone https://github.com/sabreenadaniyal/Guardrail-in-Agentic-AI.git

---

✨ Author
👩‍💻 Sabreena Daniyal
💬 "AI should be powerful, but also responsible — Guardrails make sure of that!"

---

🏷 Tags
#AI #Guardrails #AgenticAI #Python #OpenAI #ArtificialIntelligence
