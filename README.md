# 🌳 Daily Reflection Tree

Hi 👋  
This is my submission for the DT assignment.

The goal of this project is to build a **daily reflection tool** using a **deterministic decision tree** (no AI at runtime).

---

## 📌 What this project does

This tool helps a user reflect on their day by guiding them through a structured set of questions.

Instead of free text or AI responses, it:
- asks fixed questions  
- gives fixed options  
- follows a predefined path  

So every time:
👉 same answers → same result  

---

## 🧠 Reflection Structure

The reflection is designed around 3 main ideas:

### 1. Locus of Control  
Did I take ownership, or blame external factors?

### 2. Contribution vs Entitlement  
Did I focus on what I gave, or what I expected?

### 3. Radius of Concern  
Did I think only about myself, or about others too?

Each part connects to the next — it’s like a guided conversation.

---

## 🌳 Decision Tree (Part A)

- The full tree is stored in:  
  `tree/reflection-tree.json`

- It includes:
  - questions  
  - decisions  
  - reflections  
  - summary  

Everything is **predefined**, no randomness.

---

## 🤖 Agent (Part B)

I also built a simple CLI program:

📄 `agent/main.py`

It:
- loads the tree  
- asks questions  
- takes input  
- moves through the tree  

---

## 🛡️ Guardrails

To keep the system reliable:

- Only fixed options are allowed  
- Input is validated (number or text)  
- No AI or API calls at runtime  
- No free text → no ambiguity  

---

## ▶️ How to run

```bash
cd agent
python main.py
````

## Project Structure
```bash
/tree/
  reflection-tree.json
  tree-diagram.md

/agent/
  main.py

/transcripts/
  persona1.md
  persona2.md
```

### Example Paths

I added 2 sample runs:
```bash
persona1.md → more external / entitlement / self-focused

persona2.md → more internal / contribution / impact-focused
```
This shows how different answers lead to different reflections.

-----
#### 🧾 My Approach

I first understood the 3 axes and then designed questions around them.

I tried to:

- keep questions simple
- avoid judgment
- make it feel like a real reflection, not a quiz

-----
#### 🚀 What I would improve

If I had more time:

- Better question depth
- more branches
- UI instead of CLI
- smarter summary based on answers
