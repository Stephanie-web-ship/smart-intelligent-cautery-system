# Smart Intelligent Cautery System (SICS)

A Flask-based web simulation for monitoring and regulating tissue temperature during electrosurgical procedures.

## Overview

Conventional electrosurgical cautery systems rely largely on fixed power settings, which can cause excessive thermal spread, tissue carbonization, and increased surgical smoke. SICS models closed-loop temperature feedback using tissue-specific thermal limits—Minimum Effective Temperature (MET), Safe Operating Zone (SOZ), and Threshold Temperature—alongside simulated cooling behavior.

## Key Features

- Tissue type and biological material selection (`Delicate`, `Vascular`, `Skin`, `Dense`, `Fat`, `Necrotic` and mapped materials)
- Thermal safety parameter display (`min`, `safe_low–safe_high °C`, and `threshold °C`)
- Real-time temperature vs. time chart visualization using Chart.js
- Rule-based crisp logic control behavior and post-procedure cooling simulation
- Dedicated procedure view (`/procedure`) and JSON endpoints (`/get_materials/<tissue>`, `/get_values/<tissue>/<material>`, `/get_data/<material>`)

## Working Principle

In a closed-loop hardware setup, a temperature sensor near the cautery tip feeds live readings back to adjust power output and stay within safe limits. In this simulation, crisp threshold rules govern control response:

- Temperature approaching threshold -> Reduce power
- Temperature within Safe Operating Zone (SOZ) -> Maintain operation
- Temperature below minimum effective level -> Increase power

## Project Structure

sics_dashboardd/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── docs/
│   └── sics-overview.pdf
├── static/
│   └── bg.jpg
└── templates/
    ├── index.html
    └── procedure.html