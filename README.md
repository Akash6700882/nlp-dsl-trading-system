# NLP → DSL → Strategy Execution Prototype

This project implements an end-to-end pipeline that converts **natural language trading rules** into **executable trading strategies**, generates signals, and performs a **basic backtest simulation**.

The system demonstrates:
Natural Language → Structured Rule → Python Logic → Signal Generation → Backtesting → Report.

---

## 📁 Project Structure

nlp_dsl_project/
│
├── main.py              # End-to-end execution script
├── nlp_parser.py        # Natural Language → Structured Rule
├── code_generator.py   # Structured Rule → Python Logic
├── backtester.py       # Trade simulation & performance metrics
├── data.csv             # Sample OHLCV dataset
├── README.md            # Project documentation
└── dsl_specification.md# DSL grammar & rules documentation

---

## 🚀 How to Run the Project

### Step 1: Install Requirements
Make sure you have Python 3 and pandas installed:

```bash
pip install pandas
