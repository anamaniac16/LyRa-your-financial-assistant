# LyRa

![Python](https://img.shields.io/badge/python-3.12-blue)
![PyTorch](https://img.shields.io/badge/framework-pytorch-orange)
![Automation](https://img.shields.io/badge/automation-playwright-green)

LyRa is an AI-powered financial assistant built to automate routine financial tasks through natural language commands.

## Overview

LyRa uses agentic AI and browser automation to execute financial tasks such as bill payments, subscription management, and digital purchases.

After a one-time setup of user details and payment preferences, users can issue simple commands and LyRa handles the workflow automatically.

Example:

> "LyRa, pay my electricity bill."

LyRa interprets the request, navigates to the configured platform, fills in the required details, and completes the task.

## Features

• Automated bill payments  
• Subscription management  
• Digital purchases  
• Natural language command execution  
• Agent-based workflow management  
• One-time user configuration  
• Browser automation using Playwright  
• Simulated payment environments for testing  

## Use Cases

- Pay electricity bills  
- Buy online gold  
- Manage subscriptions  
- Handle recurring utility payments  
- Automate payment workflows  

## Tech Stack

- Python  
- PyTorch  
- Playwright  
- Agentic AI  
- HTML/CSS  

## Project Structure

```text
backend/
├── agent/
├── agenticai/
├── dummy_sites/
├── workflows/
├── main.py

frontend/
├── Lyra.html
├── index.html

websites/
├── electricity.html
├── gold.html
├── subscription.html

README.md
```

## How It Works

1. User completes initial setup  
2. Stores account and payment preferences  
3. User gives a command  
4. LyRa processes the intent  
5. Selects the correct workflow  
6. Navigates the platform  
7. Executes the task automatically  

## Demo Platforms

LyRa currently uses simulated platforms for:

- Electricity bill payments  
- Gold purchases  
- Subscription management  

These dummy environments are built for workflow testing and demonstration.

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python backend/main.py
```



Example:

Dashboard
<img width="1600" height="851" alt="53037cbd-832f-4660-a8fd-d917ef9013ca" src="https://github.com/user-attachments/assets/26570173-4dad-49c0-b609-28ce47b5700f" />

Payment Flow
<img width="1280" height="656" alt="c2a4c827-3495-4466-a143-aa88ee6e93e8" src="https://github.com/user-attachments/assets/bfa14266-0b5d-4e2f-9a17-920d3341b9a7" />



## Future Scope

- Real payment gateway integration  
- Banking API integration  
- Voice command support  
- Mobile application  
- Smart financial planning  

## Disclaimer

LyRa currently operates in simulated environments for demonstration and testing. It does not process real financial transactions.
