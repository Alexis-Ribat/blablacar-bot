# BlaBlaCar Scraper Bot (Dockerized)

A Python-based automation tool designed to monitor BlaBlaCar for specific carpooling trips (e.g., Sens → Paris) and send email notifications when new rides are detected.

This project is containerized using **Docker** and is optimized to run on a **Synology NAS** using a virtual display (Xvfb) to bypass "headless" detection mechanisms.

## 🚀 Features

- **Automated Scraping**: Checks BlaBlaCar trips daily or on demand.
- **Anti-Bot Evasion**: Uses `undetected-chromedriver` and a virtual display (`Xvfb`) to mimic a real user.
- **Email Alerts**: Sends a detailed summary of available trips (Departure, Arrival, Price, Driver) via Gmail SMTP.
- **Docker Ready**: Fully containerized for easy deployment on Synology NAS or any Linux server.

## 🛠️ Tech Stack

- **Python 3.10**
- **Selenium** & **Undetected Chromedriver**
- **PyVirtualDisplay** (Xvfb wrapper)
- **Docker**

## 📂 Project Structure

```text
.
├── Dockerfile          # Instructions to build the Docker image
├── requirements.txt    # Python dependencies
├── main.py             # Main scraping logic
└── README.md           # Documentation