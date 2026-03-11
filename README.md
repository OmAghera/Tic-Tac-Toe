# Tic-Tac-Toe GUI & Match Tracker 🎮

A local multiplayer desktop application built with Python and Tkinter. This project goes beyond a simple script by utilizing a modular, Object-Oriented Programming (OOP) architecture to cleanly separate the user interface, core game logic, and persistent data storage.

## ✨ Features

* **Interactive GUI:** A fully responsive, image-backed graphical interface built with Tkinter.
* **Local PvP Multiplayer:** Custom name entry for players with real-time turn tracking and state updates.
* **Persistent Session Tracking:** Automatically logs match results (Player 1, Player 2, Winner/Draw, Date, and Time) to a CSV file.
* **In-App Records Viewer:** A dedicated scrollable window to view historical match data retrieved directly from the CSV logs.
* **Modular Architecture:** Cleanly separated concerns with dedicated modules for UI rendering, algorithmic win-condition checking, and file I/O operations.

## 📁 Project Structure

* `main.py` - The entry point of the application that initializes the Tkinter root.
* `Game_UI.py` - Manages all visual components, graphical state changes, and user input events.
* `Game_logic.py` - Contains the matrix-based win-condition algorithms and draw resolution logic.
* `File_manager.py` - Handles persistent data tracking through custom CSV read/write operations.

## 🛠️ Prerequisites

To run this application, you will need **Python 3.x** installed on your system. 

You will also need the `Pillow` library for image rendering. You can install it via pip:
```bash
pip install Pillow