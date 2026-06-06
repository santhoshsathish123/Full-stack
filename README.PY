# Full-Stack Task Tracker App (Python + FastAPI)

A modern, lightweight Full-Stack Task Management application built using **Python (FastAPI)** for the backend and **HTML/CSS/JavaScript** for the frontend. This project demonstrates a decoupled client-server architecture using standard REST API design practices.

Developed as part of the full-stack developer internship at **CODTECH IT Solutions**.

---

## 🚀 Features
- **Create Tasks:** Add new tasks seamlessly through an intuitive frontend UI.
- **Read Tasks:** Dynamically fetch and list tasks straight from the server memory on page load.
- **Delete Tasks:** Remove individual tasks using a clean interaction cycle.
- **FastAPI Documentation:** Auto-generated Interactive API docs out-of-the-box (`/docs`).
- **Modern Responsive Design:** A minimalist, centered task card interface styled natively.

---

## 🛠️ Tech Stack

### Backend (The Brain)
- **Framework:** [FastAPI](https://fastapi.tiangolo.com/) (Asynchronous Python Web Framework)
- **Server:** [Uvicorn](https://www.uvicorn.org/) (Lightning-fast ASGI server implementation)
- **Data Validation:** [Pydantic](https://docs.pydantic.dev/) (Data serialization and structural typing)

### Frontend (The Interface)
- **Structure & Style:** Semantic HTML5 & Responsive CSS3 Grid/Flexbox mechanics
- **Logic:** Vanilla JavaScript using Async/Await Native `fetch()` API for asynchronous network actions

---

## 📂 Project Directory Structure

Ensure your workspace directory looks exactly like this before spinning up the server:

```text
full-stack/
│
├── main.py              # FastAPI application & API endpoints configuration
├── README.md            # Project documentation and setup guide
└── templates/
    └── index.html       # Client interface UI structure and network logic
Installation & Setup
Prerequisites
Make sure you have Python 3.8+ installed on your operating system.
1. Clone the Repositorygit clone [https://github.com/santhoshsathish123/full-stack.git](https://github.com/santhoshsathish123/full-stack.git)
cd full-stack
2. Install Project Dependencies
Run the following installation command in your terminal wrapper to set up the necessary third-party modules via the Python Package Index (PyPI):python -m pip install fastapi uvicorn
3. Run the Backend Server
Start the local development server with live-reloading enabled by executing:python -m uvicorn main:app --reload
4. Open the Web Application
Once the terminal outputs Application startup complete, open your web browser of choice and visit the local network loopback address:[http://127.0.0.1:8000](http://127.0.0.1:8000)
API Endpoints Documentation
FastAPI builds explicit documentation interfaces natively. You can explore and test the endpoints directly by opening http://127.0.0.1:8000/docs in your browser.Method Endpoint Description Request Body
GET / Serves the main UI page (index.html) None
GET /api/tasks Fetches the complete list of available tasks None
POST /api/tasks Creates and persists a new task in server memory {"title": "string"}
DELETE /api/tasks/{task_id} Removes a specific task using its unique system ID NoneHow it Works Under the Hood
Frontend Interaction: When you fill out the task form and hit Add, the custom JavaScript function captures the string input.
Network Payload: An asynchronous HTTP POST request carries the serialized JSON object across port 8000.
Backend Parsing: FastAPI converts the request data structures directly into a structured Python Pydantic Model (Task), increments the database counter, and registers it to the temporary dictionary array (tasks_db).
DOM Synchronization: The client browser receives a secure HTTP validation code, clears out the active form viewport fields, and dynamically updates the visual list element without requiring a full page refresh.### 💾 Reminder to Save and Push
Once you paste this in:
1. Hit **`Ctrl + S`** to save the file.
2. Go down to your terminal and run the final command to upload everything to GitHub:
   ```bash
   git add .
   git commit -m "Update README with official repository information"
   git push