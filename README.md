Todo App – FastAPI

A simple and efficient Todo application built using FastAPI. This project provides RESTful APIs to create, read, update, and delete todo tasks.

🚀 Features
Create new todo tasks
Retrieve all todo tasks
Retrieve a single todo by ID
Update existing todo tasks
Delete todo tasks
Fast and lightweight REST API
Automatic API documentation using Swagger UI
🛠️ Tech Stack
Python – Programming language
FastAPI – Backend web framework
Uvicorn – ASGI server
Pydantic – Data validation
Database – Add your database (SQLite / PostgreSQL / MySQL)
📁 Project Structure
text
todo-fastapi/
│
├── Todo_App/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   └── routes.py
│
├── requirements.txt
├── .env
├── .gitignore
└── README.md

⚙️ Installation and Setup
1. Clone the repository
bash
git clone <your-repository-url>
cd todo-fastapi

2. Create a virtual environment
bash
python -m venv venv


Activate the virtual environment:

Windows:

bash
venv\Scripts\activate


Linux / macOS:

bash
source venv/bin/activate

3. Install dependencies
bash
pip install -r requirements.txt

4. Run the application
bash
uvicorn app.main:app --reload


The application will be available at:

text
http://127.0.0.1:8000

📚 API Documentation

FastAPI automatically generates interactive API documentation.

Swagger UI: http://127.0.0.1:8000/docs
ReDoc: http://127.0.0.1:8000/redoc
🔗 API Endpoints
Method	Endpoint	Description
GET	/todos	Get all todos
GET	/todos/{todo_id}	Get a todo by ID
POST	/todos	Create a new todo
PUT	/todos/{todo_id}	Update a todo
DELETE	/todos/{todo_id}	Delete a todo
📩 Example API Request
Create a Todo

POST /todos

Request Body:

json
{
  "title": "Learn FastAPI",
  "description": "Build a Todo REST API",
  "completed": false
}


Example Response:

json
{
  "id": 1,
  "title": "Learn FastAPI",
  "description": "Build a Todo REST API",
  "completed": false
}

🧪 Testing

Run tests using:

bash
pytest

🤝 Contributing

Contributions are welcome!

Fork the repository.
Create a new branch.
Make your changes.
Submit a pull request.
📄 License

This project is licensed under the MIT License.

Developed with ❤️ using FastAPI and Python.