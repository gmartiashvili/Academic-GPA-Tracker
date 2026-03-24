# Academic GPA Tracker
#### Video Demo: <https://youtu.be/qysUMoc4A00>

## Description:
This project, **Academic GPA Tracker**, is a command-line tool designed to help students manage their academic records efficiently. Keeping track of grades and calculating GPA manually can be tedious, so I developed this Python application to automate the process while ensuring data is saved and organized.

The application provides a structured way to store semester data, including subject names, credits, and grades. It automatically calculates the **GPA (Grade Point Average)** for each semester and a **Cumulative GPA** for all recorded data across multiple semesters.

### Key Features:
* **File Management**: Users can create new `.json` files or load existing ones to manage their data. This ensures that a student can have different profiles or backup their academic history.
* **Semester Operations**: The program allows users to add, edit, or delete entire semesters, providing full control over the academic timeline.
* **Subject Operations**:
    * Add new subjects to any specific semester.
    * Edit existing subject details such as credit hours and grades.
    * **Delete individual subjects** to correct entry errors or reflect academic changes.
* **GPA Calculation**: Real-time calculation of both Semester GPA and Cumulative GPA using weighted averages based on credits.
* **Data Visualization**: I integrated the `tabulate` library to present the data in a clean, professional grid format, making it easy for the user to review their performance.

### Project Structure:
* **`project.py`**: This is the heart of the application. It contains the main logic for file handling, semester management, and GPA calculations. I implemented a modular approach using classes like `File` and `Semester` to keep the code organized and maintainable.
* **`test_project.py`**: To ensure the reliability of the system, I wrote several unit tests using `pytest`. These tests verify that input validation works correctly, files are created as expected, and GPA calculations are mathematically accurate.
* **`requirements.txt`**: This file lists the necessary external libraries, specifically `tabulate`, which is required for the user interface.
* **`README.md`**: This document, providing a detailed overview and instructions for the project.

### Installation and Usage:
To run this project, first clone the repository and install the dependencies:
```bash
pip install -r requirements.txt
python project.py
