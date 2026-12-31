# Personal Blog

A personal blog built with Django to publish and share articles.

The blog includes article management, rich text editing with CKEditor 5, article search, topic filtering, and pagination.

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/fadhilabdurrohman/personal-blog.git
   cd personal-blog
   ```

2. Create and activate a virtual environment:

    ```bash
    python -m venv .venv
    ```

3. Install dependencies:

    ```bash
    python -m pip install -r requirements.txt
    ```

4. Apply migrations:

    ```bash
    python manage.py migrate
    ```

5. Run the development server

    ```bash
    python manage.py runserver
    ```

6. Open `http://127.0.0.1:8000/` in your browser.