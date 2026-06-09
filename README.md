# Binance Futures Testnet Trading Bot

## Overview

A Python-based trading bot for Binance Futures Testnet (USDT-M) that supports placing MARKET and LIMIT orders through a command-line interface (CLI).

The application follows a modular structure with separate layers for:

* Binance API client
* Order execution
* Input validation
* Logging
* CLI interaction

---

## Features

* Place MARKET Orders
* Place LIMIT Orders
* BUY and SELL support
* Command Line Interface (CLI)
* Input Validation
* Structured Logging
* Exception Handling
* Modular Code Structure
* Binance Futures Testnet Integration

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading_bot.log
│
├── .env.example
├── .gitignore
├── cli.py
├── test_connection.py
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone Repository

```bash
git clone <repository-url>
cd trading_bot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Setup

Create a `.env` file in the project root directory:

```env
API_KEY=your_api_key
API_SECRET=your_api_secret
```

A sample configuration file is provided as:

```text
.env.example
```

---

## Binance Futures Testnet

Base URL used:

```text
https://testnet.binancefuture.com
```

---

## Usage

### Place a MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 65000
```

---

## Input Validation

The application validates:

* Symbol input
* Order side (BUY / SELL)
* Order type (MARKET / LIMIT)
* Quantity
* Price requirement for LIMIT orders

Examples:

Invalid Side:

```bash
python cli.py --symbol BTCUSDT --side ABC --type MARKET --quantity 0.001
```

Missing LIMIT Price:

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001
```

---

## Logging

All API requests, responses, and errors are logged to:

```text
logs/trading_bot.log
```

Example log output:

```text
INFO - Request: BTCUSDT BUY MARKET
ERROR - APIError(code=-2015): Invalid API-key, IP, or permissions for action
```

---

## Error Handling

The application handles:

* Invalid user inputs
* Missing required arguments
* Binance API errors
* Network-related failures
* Unexpected runtime exceptions

---

## Assumptions

* User has a valid Binance Futures Testnet account.
* API credentials are configured in the `.env` file.
* API key has the required permissions for Futures trading.
* Internet connection is available during execution.

---

## Dependencies

* python-binance
* python-dotenv

Install using:

```bash
pip install -r requirements.txt
```

---

## Author

Python Developer Application Task Submission

Built for the Primetrade.ai Hiring Assessment.
