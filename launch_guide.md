# How to Run the Smart University ERP

Follow these steps to start both the backend (Django) and the frontend (Vite/React) to access the website.

## 1. Start the Backend (Django)
The backend handles the data, authentication, and logic.

1.  **Open a new terminal** (PowerShell or Command Prompt).
2.  **Navigate to the backend folder**:
    ```powershell
    cd "d:\practice fyp\smart_university_erp\backend"
    ```
3.  **Activate the Virtual Environment**:
    ```powershell
    ..\venv\Scripts\activate
    ```
4.  **Run the Backend Server**:
    ```powershell
    python manage.py runserver
    ```
    *The backend will be running at `http://localhost:8000/`.*

> [!NOTE]
> If this is your first time running it, you may need to run migrations:
> `python manage.py migrate`

---

## 2. Start the Frontend (Vite/React)
The frontend provides the user interface you see in the browser.

1.  **Open another terminal** (Keep the backend terminal running).
2.  **Navigate to the frontend folder**:
    ```powershell
    cd "d:\practice fyp\smart_university_erp\frontend"
    ```
3.  **Run the Development Server**:
    ```powershell
    npm run dev
    ```
    *Vite will start and provide a URL, typically `http://localhost:5173/`.*

---

## 3. Access the Website
Once both servers are running:
1.  Open your browser.
2.  Go to the URL provided by the frontend terminal (usually **`http://localhost:5173`**).
3.  You can now interact with the Smart University ERP!

> [!TIP]
> Make sure both terminals remain open. If you close one, that part of the application will stop working.
