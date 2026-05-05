# FastAPI MongoDB Boilerplate

This is a boilerplate for building robust APIs using FastAPI and MongoDB (via Beanie ODM and Motor).

## Features
- **FastAPI**: Modern, fast web framework for building APIs.
- **Beanie ODM**: Asynchronous Python object-document mapper for MongoDB, based on Motor and Pydantic.
- **Pydantic Settings**: For type-safe environment configuration.

## Setup Instructions

1. **Create a virtual environment (optional but recommended)**:
   ```bash
   python -m venv venv
   source venv/bin/activate # On Windows use `venv\Scripts\activate`
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Database Setup**:
   Ensure MongoDB is running locally on `mongodb://localhost:27017` or update the `MONGODB_URI` in `.env` or `app/core/config.py`.

4. **Run the server**:
   ```bash
   uvicorn main:app --reload
   ```

5. **View API documentation**:
   Open your browser and navigate to `http://127.0.0.1:8000/docs` to see the automatic interactive API documentation (Swagger UI).
