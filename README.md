# 🧠 Claude Psychometric & Behavioral Skills Suite

A collection of **executable Agent Skills** for [Claude](https://claude.ai) and **Claude Code** that go beyond simple text generation. Each skill combines natural language behavioral analysis with **deterministic Python scripts** to calculate quantitative metrics, statistical rarity, and standardized intelligence scores.

---

## ✨ Included Skills

### 1. 📊 Personality Rarity Profiler (`personality-rarity-profiler`)
Calculates how rare a user's psychological makeup is in the general population using joint probability, Big Five standard deviations, and paradoxical trait intersections.
- **Outputs:** Rarity percentage (e.g., `Top 1.4%`), `1 in X people` ratio, rarity tier, and social trade-offs.
- **Engine:** `scripts/rarity_calculator.py`

### 2. 🧩 Multi-Intelligence Profiler (`multi-intelligence-profiler`)
Evaluates **Cognitive (IQ)**, **Emotional (EQ)**, and **Social (SQ)** intelligence across 9 sub-metrics and converts them into standardized scores (Mean: `100`, SD: `15`) alongside population percentiles.
- **Outputs:** Standardized IQ/EQ/SQ scores, population percentiles, composite index, and synergy balance status.
- **Engine:** `scripts/intelligence_scorer.py`

### 3. 🔍 Deep Personality Analyzer (`deep-personality-analyzer`)
Performs a deep behavioral audit to quantify core psychological strengths, blind-spot vulnerability load, logic-vs-emotion ratio, and primary defense mechanisms.
- **Outputs:** Psychological Resilience Score (`/100`), Blind-Spot Risk Score (`/100`), Cognitive Balance (`%`), and Defense Mechanism classification.
- **Engine:** `scripts/personality_metrics.py`

---

## 🚀 Installation

### Option A: Claude Web / Desktop (`claude.ai`)
1. Download or clone this repository.
2. Zip each skill folder individually (e.g., `personality-rarity-profiler.zip`), ensuring `SKILL.md` and `scripts/` are at the root of the archive.
3. Go to **Settings -> Capabilities** and enable **Code execution and file creation**.
4. Navigate to **Customize -> Skills -> Create Skill -> Upload a skill** and upload each `.zip` file.

### Option B: Claude Code (CLI)
Copy the skill folders directly into your global or project-level skills directory:
```bash
cp -r personality-rarity-profiler multi-intelligence-profiler deep-personality-analyzer ~/.claude/skills/
```

---

## 💬 How to Use (طريقة الاستخدام)

These skills adapt automatically to your conversation context:

1. **After a long conversation (Most Accurate):**
   Simply ask Claude at the end of a rich discussion:
   - *"Calculate my personality rarity in society"* / *"احسب نسبة ندرة شخصيتي في المجتمع"*
   - *"Measure my IQ, EQ, and SQ scores"* / *"قيّم درجات ذكائي IQ و EQ و SQ"*
   - *"Give me a deep psychological analysis of my strengths and weaknesses"* / *"حلل شخصيتي وميزاتي ونقاط ضعفي"*

2. **In a brand-new empty chat:**
   Trigger any skill directly. Claude will automatically switch to **Interactive Mode** and ask you 5–6 targeted scenario questions before running the Python calculation engine.

3. **With external text:**
   Paste your essays, journal entries, or messages and ask Claude to run any of the three profilers on them.

---

## ⚠️ Disclaimer
These tools provide **behavioral and linguistic estimates** powered by statistical models and LLM pattern recognition. They are designed for self-reflection and educational purposes and are **not** substitutes for clinical psychological assessments.
