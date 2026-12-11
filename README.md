# EquityFlow — Stock Portfolio Tracker

<p align="center">
  <strong>A simple, interactive stock portfolio tracker built as part of the CodeAlpha Python Programming Internship.</strong>
  <br />
  Track sample stock holdings, calculate investment value, manage quantities, and export your portfolio.
</p>

<p align="center">
  <a href="https://codealpha-stockportfoliotracker.beebijan10.workers.dev/"><strong>🌐 Live Demo</strong></a>
  &nbsp;•&nbsp;
  <a href="https://github.com/Beebijan-cse/CodeAlpha_StockPortfolioTracker"><strong>📂 Source Code</strong></a>
</p>

---

## 📌 About the Project

**EquityFlow** is a beginner-friendly stock portfolio tracker that calculates the total value of stock holdings using predefined sample prices.

The project includes two implementations:

- **Python CLI application** — demonstrates the core Python concepts requested in the task, including dictionaries, user input, calculations, and CSV file handling.
- **Web dashboard** — provides a visual way to add and remove holdings, view portfolio summaries, and export the data as a CSV file.

> **Note:** This is an educational project. Stock prices are hardcoded sample values, not live market prices. It does not provide investment advice or connect to a brokerage or stock exchange.

## ✨ Features

### Python application
- Displays the available stocks and their predefined prices.
- Adds stocks and combines quantities when the same stock is added again.
- Updates the quantity of an existing holding.
- Removes stocks from the portfolio.
- Calculates each holding's investment value and the total portfolio value.
- Exports the portfolio summary to a CSV file.
- Handles invalid menu choices, stock names, and quantities.
- Allows users to cancel stock and quantity prompts using `BACK`.

### Web dashboard
- Dashboard cards for total investment, number of stocks, and total shares.
- Stock explorer with five predefined companies.
- Add stocks through a form and automatically combine repeated holdings.
- Remove holdings with a confirmation prompt.
- Portfolio table with price, quantity, and investment value.
- Export holdings to a downloadable CSV file.
- Saves browser portfolio data in `localStorage`, so it remains available after refreshing the same browser.

## 🧰 Tech Stack

| Part | Technologies |
|---|---|
| Python application | Python, dictionaries, functions, input/output, CSV module |
| Web interface | HTML5, CSS3, JavaScript |
| Browser storage | localStorage |
| Icons | Lucide |
| Deployment | Cloudflare Workers static assets |

## 📊 Sample Stock Prices

The project uses the following predefined sample prices in Indian Rupees (INR):

| Stock symbol | Company | Sample price |
|---|---|---:|
| TCS | Tata Consultancy Services | ₹3,500 |
| INFY | Infosys Limited | ₹1,800 |
| WIPRO | Wipro Limited | ₹550 |
| RELIANCE | Reliance Industries | ₹1,500 |
| HDFC | HDFC Bank | ₹1,700 |

**Calculation:**

```text
Investment Value = Stock Price × Quantity
Total Investment = Sum of all individual investment values
```

For example, if you add 2 TCS shares:

```text
₹3,500 × 2 = ₹7,000
```

## 🚀 Live Demo

Try the deployed web application:

**[Open EquityFlow](https://codealpha-stockportfoliotracker.beebijan10.workers.dev/)**

## 💻 Run the Python Application Locally

### 1. Clone the repository

```bash
git clone https://github.com/Beebijan-cse/CodeAlpha_StockPortfolioTracker.git
```

### 2. Open the project folder

```bash
cd CodeAlpha_StockPortfolioTracker
```

### 3. Run the Python program

Make sure Python 3 is installed, then run:

```bash
python 2.py
```

On some systems, use:

```bash
python3 2.py
```

### 4. Use the menu

Choose an option from the menu to view available stocks, add or update holdings, remove stocks, view the portfolio, or save the summary.

When you choose **Save Portfolio to CSV**, the program creates:

```text
portfolio_summary.csv
```

The CSV file is saved in the current working directory.

## 🖥️ Run the Web Dashboard Locally

1. Clone or download this repository.
2. Open the `public` folder.
3. Open `index.html` in a modern web browser.

The dashboard runs in the browser. No Python server or database is required for the current frontend implementation.

## 📁 Project Structure

```text
CodeAlpha_StockPortfolioTracker/
│
├── 2.py                      # Python command-line application
├── 2.html                    # Original HTML source
├── 2.css                     # Original stylesheet
├── 2.js                      # Original JavaScript source
│
├── public/
│   ├── index.html            # Web dashboard entry point
│   ├── 2.css                 # Dashboard styling
│   └── 2.js                  # Dashboard functionality
│
├── wrangler.jsonc            # Cloudflare configuration
└── README.md
```

## 🧠 Python Concepts Practised

This project helped me practise and apply:

- **Dictionaries** — storing predefined stock prices and portfolio quantities.
- **Input and output** — collecting user choices and displaying results.
- **Conditional statements and loops** — building the interactive menu and validating input.
- **Functions** — separating tasks into reusable operations.
- **Basic arithmetic** — calculating individual and total investment values.
- **File handling** — writing portfolio summaries to a CSV file.
- **Exception handling** — handling file errors and graceful program termination.

## 🔍 Important Project Notes

- All stock prices are fixed sample values defined in the source code.
- The web dashboard and Python CLI are separate implementations.
- The web dashboard uses browser `localStorage`; it is not connected to the Python program or a backend database.
- Browser data is stored locally for the same browser and device. It is not automatically synced across devices.
- The project is intended for learning and demonstration, not real-world trading or financial decisions.

## 🎯 Internship Task

**Program:** CodeAlpha — Python Programming Internship  
**Project:** Task 2 — Stock Portfolio Tracker

The goal of this task was to build a simple stock tracker using a hardcoded price dictionary, user input, basic calculations, and optional file handling.

## 👩‍💻 Author

**A. Beebijan**  
B.Tech Computer Science and Engineering Student

- GitHub: [Beebijan-cse](https://github.com/Beebijan-cse)
- LinkedIn: [A. Beebijan](https://www.linkedin.com/in/a-beebijan-76703b42a/)

---

<p align="center">
  <strong>Built with Python and web technologies — one project at a time.</strong>
</p>
