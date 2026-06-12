# Binance Futures Testnet Trading Bot

## Overview

This project is a simplified trading bot built using **Python 3** that interacts with the **Binance USDT-M Futures Testnet**. It supports placing **MARKET**, **LIMIT**, and **STOP_MARKET** orders through a command-line interface while maintaining a modular architecture, logging, and error handling.

---

## Features

* Place **MARKET** orders
* Place **LIMIT** orders
* Bonus: **STOP_MARKET** order support
* Supports both **BUY** and **SELL**
* Command-line interface using `argparse`
* Input validation
* Structured project architecture
* API request and response logging
* Exception handling for API and network errors

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── __init__.py
│
├── cli.py
├── requirements.txt
├── README.md
├── bot.log
├── .env.example
└── .gitignore
```

---

## Requirements

* Python 3.9+
* Binance Futures Testnet Account
* Binance Futures Testnet API Key & Secret

---

## Configuration

The project includes a pre-configured `.env` file containing the Binance Futures Testnet API credentials required to run the application.

No additional API configuration is necessary.

Simply install the required dependencies and execute the desired CLI command.

> **Note:** The included credentials are intended solely for evaluation of this assignment on the Binance Futures Testnet environment.

---

## Installation

### 1. Clone the repository or extract the ZIP

```
git clone <repository-url>
cd trading_bot

```

### 2. Create and activate a virtual environment

```
python -m venv venv

```

**Windows**

```
venv\Scripts\activate

```

**Linux/macOS**

```
source venv/bin/activate

```

### 3. Install dependencies

```
pip install -r requirements.txt

```

No further configuration is required since the `.env` file is already included.

---

## Running the Application

### MARKET BUY

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001

```

### MARKET SELL

```
python cli.py --symbol BTCUSDT --side SELL --type MARKET --qty 0.001

```

### LIMIT BUY

```
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --qty 0.001 --price 50000

```

### LIMIT SELL

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 70000

```

### STOP_MARKET (Bonus)

```
python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --qty 0.001 --stop-price 60000

```

---

## Example Output

### MARKET Order

```
--- Starting Trading Bot ---

INFO: Preparing MARKET BUY order for 0.001 BTCUSDT

INFO: Order executed successfully!

INFO: Details ->
OrderID: 15005932850
Status: FILLED
Executed: 0.0010
Avg Price: 62998.800000
```

---

### LIMIT Order

```
--- Starting Trading Bot ---

INFO: Preparing LIMIT BUY order for 0.001 BTCUSDT

INFO: Order executed successfully!

INFO: Details ->
OrderID: 15005941656
Status: NEW
Executed: 0.0000
Avg Price: 0.00
```

---

## Logging

All API requests, responses, and exceptions are recorded in:

```
bot.log
```

The log file includes:

* Order request details
* Binance API responses
* Successful order execution logs
* Error messages and exceptions

---

## Error Handling

The application handles:

* Invalid user input
* Missing required parameters
* Binance API errors
* Network request failures
* Unexpected runtime exceptions

---

## Assumptions

* The user has an active Binance **USDT-M Futures Testnet** account.
* Valid Testnet API credentials are configured in the `.env` file.
* The Futures wallet contains sufficient demo funds.
* The trading symbol exists on Binance Futures Testnet.
* Internet connectivity is available during execution.

---

## Dependencies

All required packages are listed in `requirements.txt`.

Example:

```
python-binance
python-dotenv
requests
```

Install using:

```bash
pip install -r requirements.txt
```

---

## Bonus Feature

This project includes support for **STOP_MARKET** orders in addition to the required MARKET and LIMIT order types.

---

## Deliverables Included

* Source Code
* README.md
* requirements.txt
* MARKET order log
* LIMIT order log
* Structured project architecture
* Logging and exception handling

---

## Author

**Mugilan B**
