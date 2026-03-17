# Malicious JavaScript Detector

## Overview

Modern websites rely heavily on JavaScript, but not all scripts are safe. Some are intentionally designed to manipulate, redirect, or exploit users without their knowledge.

This project analyzes JavaScript code from websites and flags potentially malicious behavior using static analysis techniques. It focuses on identifying suspicious patterns and obfuscation that are commonly used in real-world attacks.

---

## Why This Project

This project was built to explore how malicious scripts operate in real-world scenarios and how basic detection mechanisms can be implemented without relying on heavy frameworks.

It reflects an interest in:

* Web security
* Threat detection
* Understanding attacker techniques

---

## Features

* Extracts both inline and external JavaScript from a given URL
* Detects usage of potentially dangerous functions such as:

  * eval()
  * document.write()
  * atob()
* Identifies signs of obfuscated or encoded scripts
* Assigns a risk level (Low, Medium, High) based on detected patterns
* Generates a structured and readable scan report

---

## Tech Stack

* Python
* BeautifulSoup (HTML parsing)
* Requests (HTTP handling)

---

## Project Structure

```
malicious-js-detector/
│
├── main.py          # Entry point
├── extractor.py     # Script extraction logic
├── analyzer.py      # Detection and analysis
├── utils.py         # Output formatting
├── requirements.txt
└── README.md
```

---

## How to Run

1. Clone the repository:

```
git clone https://github.com/your-username/malicious-js-detector.git
cd malicious-js-detector
```

2. Install dependencies:

```
pip install -r requirements.txt
```

3. Run the program:

```
python main.py
```

4. Enter a website URL when prompted.

---

## Example Use Case

This tool can be used to:

* Analyze unfamiliar websites before interacting with them
* Understand how JavaScript-based attacks may appear
* Experiment with basic static analysis techniques

---

## Limitations

* Uses rule-based detection, not machine learning
* May produce false positives or miss advanced threats
* Does not execute JavaScript (static analysis only)

---

## Future Improvements

* Integration with machine learning models for better accuracy
* Browser extension for real-time scanning
* Dashboard for visualizing risk scores
* Continuous learning from new threat patterns

---

## Learning Outcomes

* Web scraping and content extraction
* Pattern-based threat detection
* Code structuring and modular design
* Practical exposure to web security concepts

---

## Disclaimer

This project is intended for educational purposes only. It should not be used as a replacement for professional security tools.
