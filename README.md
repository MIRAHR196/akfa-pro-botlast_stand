# 🏢 Akfa Pro — Automated Window & Door Pricing Calculator

**Akfa Pro** is a business-oriented automation system built to calculate exact manufacturing costs for PVC/Aluminum windows, doors, and partitions (vitraj/rom). Designed with a strict **QA-first mindset**, the engine enforces real-world business constraints, localized user interactions (Uzbek), and clean Object-Oriented architecture.

---

## 🚀 Key Features

* **Strict Input Validation & QA Guardrails:** 
  * Enforces exact 9-digit Uzbekistan phone numbers (`+998` formatting) and blocks invalid string inputs.
  * Protects dimensional inputs (`width` and `height` in meters) against negative numbers, zero values, and non-numeric strings (`try-except` error handling).
* **Multi-Product Business Logic:**
  * Supports **Windows** (*Deraza*), **Doors** (*Eshik*), and **Partitions** (*Vitraj / Rom*) with distinct base pricing per square meter.
* **4 Color Variants & Price Surcharges:**
  * `1` — **White** (*Oq*) — Base rate
  * `2` — **Black / Wet Asphalt** (*Qora / Mokriy asfalt*) — `+200,000 UZS/m²`
  * `3` — **Brown** (*Jigarrang / Yodviy*) — `+250,000 UZS/m²`
  * `4` — **Golden Oak / Wood Lamination** (*Oltin dub*) — `+300,000 UZS/m²`
* **5 Opening Mechanisms:**
  * Supports standard outward/inward left and right openings (`O'ngga`, `Chapga`, `O'ngga ichkariga`, `Chapga ichkariga`) as well as complex tilt-and-turn hardware (`Slojniy` — `+150,000 UZS`).
* **Localized UX (Uzbek):** Designed for real-world local customers and masters with dual input support (numeric selection or text keywords).

---

## 🛠️ Tech Stack & Architecture

* **Language:** Python 3.x
* **Architecture:** Object-Oriented Programming (`Intro` & `WindowCalculator` decoupled classes)
* **Version Control:** Git / GitHub

---

## 📂 Project Structure

```text
akfa-pro-bot2/
├── oop.py          # Core OOP classes, validation engine, and pricing calculator
└── README.md       # Project documentation and engineering roadmap
