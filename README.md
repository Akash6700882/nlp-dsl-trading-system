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

##  How to Run the Project

### Step 1: Install Requirements
Make sure you have Python 3 and pandas installed:

## 🔹 Sample Input (Natural Language)



Buy when close price is greater than 20-day SMA and volume is above 1 million.
Exit when close falls below SMA.


---

## 🔹 Sample Output



Trades:
{'entry_date': '2023-01-02', 'exit_date': '2023-01-03', 'entry_price': 107, 'exit_price': 109, 'profit': 2}

Backtest Report:
Total Return: 2
Max Drawdown: 0
Number of Trades: 1


---

## 🔹 Technologies Used

- Python
- Pandas
- NLP Rule Parsing
- Technical Indicators
- Domain Specific Language (DSL)
- Algorithmic Trading Logic

---

## 🔹 Use Cases

- Quantitative Trading Research
- NLP-based Automation Systems
- Financial Strategy Prototyping
- AI in FinTech Applications

---

## 🔹 Future Improvements

- Support for more indicators (RSI, MACD)
- Deep Learning based NLP parser
- Web-based UI
- Live market data integration
- Risk management module

---

##  Author

Aakash  
Electrical & Electronics Engineering  
IIT Guwahati  
