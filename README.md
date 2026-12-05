FastAPI Todo – Full Stack Application

A full-stack Todo Management Application built with FastAPI. It provides secure user authentication, Todo CRUD operations, user profile management, password updates, and administrative functionality.

🚀 Live Application
Resource	URL
Live API	https://fast-api-todo-full-stack-app.onrender.com
Swagger Documentation	https://fast-api-todo-full-stack-app.onrender.com/docs
OpenAPI Schema	https://fast-api-todo-full-stack-app.onrender.com/openapi.json
✨ Features
User registration and authentication.
OAuth2 password-based authentication with JWT-style bearer token support.
Secure Todo management.
Create, read, update, and delete Todo tasks.
User profile management.
Change account password.
Admin access to all Todo tasks.
Individual Todo deletion by administrators.
Interactive API documentation.
Health check endpoint.
Server-rendered login, registration, Todo, and profile pages.
🛠️ Tech Stack
Backend: Python, FastAPI
API Documentation: Swagger UI, OpenAPI 3.1
Authentication: OAuth2 Password Flow, Bearer Token
Data Validation: Pydantic
Deployment: Render
📂 API Endpoints

Base URL:

text
https://fast-api-todo-full-stack-app.onrender.com

1. General Endpoints
Method	Endpoint	Description
GET	/	Home endpoint
GET	/healthy	Health check
2. Authentication Endpoints
Method	Endpoint	Description
GET	/auth/login-page	Render login page
GET	/auth/register-page	Render registration page
POST	/auth/	Register a new user
POST	/auth/token	Login and generate access token
Register User

POST /auth/

Request Body:

json
{
  "email": "john@example.com",
  "username": "john",
  "first_name": "John",
  "last_name": "Doe",
  "password": "password123",
  "role": "user",
  "phone_number": "9876543210"
}


Required fields:

email
username
first_name
last_name
password
role
phone_number
Login

POST /auth/token

Content-Type: application/x-www-form-urlencoded

Parameter	Description
username	Registered username
password	Account password
grant_type	Optional; password if supplied
scope	Optional
client_id	Optional
client_secret	Optional

Example response:

json
{
  "access_token": "your_access_token",
  "token_type": "bearer"
}


Use the returned access token to authorize protected endpoints.

http
Authorization: Bearer YOUR_ACCESS_TOKEN

3. Todo Endpoints
Method	Endpoint	Description	Authentication
GET	/todos/todo-page	Render Todo page	Not specified
GET	/todos/add-todo-page	Render Add Todo page	Not specified
GET	/todos/edit-todo-page/{todo_id}	Render Edit Todo page	Not specified
GET	/todos/	Get all user's Todos	Required
POST	/todos/	Create a Todo	Required
GET	/todos/{todo_id}	Get Todo by ID	Required
PUT	/todos/{todo_id}	Update Todo	Required
DELETE	/todos/{todo_id}	Delete Todo	Required
Create Todo

POST /todos/

Request Body:

json
{
  "title": "Learn FastAPI",
  "description": "Complete FastAPI project",
  "priority": 1,
  "complete": false
}


Fields:

Field	Type	Validation
title	string	Minimum 3 characters
description	string	Minimum 3 characters
priority	integer	Greater than 0 and less than 6
complete	boolean	Required
Get All Todos

GET /todos/

Returns all Todo tasks belonging to the authenticated user.

Get Todo by ID

GET /todos/{todo_id}

Example:

text
GET /todos/1


The Todo ID must be a positive integer.

Update Todo

PUT /todos/{todo_id}

Request Body:

json
{
  "title": "Learn Advanced FastAPI",
  "description": "Build a complete Todo application",
  "priority": 2,
  "complete": true
}


Successful response: 204 No Content

Delete Todo

DELETE /todos/{todo_id}

Example:

text
DELETE /todos/1


Successful response: 204 No Content

4. Admin Endpoints
Method	Endpoint	Description
GET	/admin/todo	Retrieve all Todo tasks
DELETE	/admin/todo/{todo_id}	Delete a Todo by ID

Both endpoints require authentication.

5. User Management Endpoints
Method	Endpoint	Description
GET	/user/user-profile-page	Render profile page
GET	/user/edit-user-profile-page	Render edit profile page
GET	/user/edit-change-password-page	Render change password page
GET	/user/	Get current authenticated user
PUT	/user/change_password	Change account password
PUT	/user/update_user_profile	Update user profile
Get Current User

GET /user/

Requires Bearer Token authentication.

Update User Profile

PUT /user/update_user_profile

Request Body:

json
{
  "first_name": "John",
  "last_name": "Smith",
  "phone_number": "9876543210"
}


All three fields are required.

Successful response: 204 No Content

Change Password

PUT /user/change_password

Request Body:

json
{
  "current_password": "oldpassword123",
  "new_password": "newpassword123"
}


Validation:

Both fields are required.
New password must contain at least 6 characters.

Successful response: 204 No Content

🔐 Authentication

The application uses OAuth2 Password Flow.

To access protected endpoints:

Register an account using /auth/.
Log in using /auth/token.
Copy the returned access_token.
Open Swagger UI.
Click the Authorize button.
Enter your credentials using the OAuth2 password flow, or provide the bearer token as requested.
Execute protected API requests.

The protected endpoints include:

Todo CRUD operations.
Admin Todo operations.
Current user profile.
Password updates.
Profile updates.
📋 Request Validation

The API uses Pydantic schemas for request validation.

Schema	Purpose
Create_User_Request	User registration
Todo_Request	Todo creation and updates
Change_Password_Request	Password changes
Update_User_Profile	Profile updates
Token	Authentication response
HTTPValidationError	Validation error response

Invalid request data can return:

http
422 Unprocessable Entity

⚙️ Getting Started
Prerequisites
Python 3.10+
pip
Git
1. Clone the Repository
bash
git clone https://github.com/rahulshaf/Fast_API_Todo_Full_Stack_App

2. Navigate to the Project
bash
cd YOUR_PROJECT_DIRECTORY

3. Create a Virtual Environment
bash
python -m venv venv


Activate it:

Windows:

bash
venv\Scripts\activate


Linux / macOS:

bash
source venv/bin/activate

4. Install Dependencies
bash
pip install -r requirements.txt

5. Configure Environment Variables

Create a .env file in the project root.

Add the environment variables required by your application.

Example:

env
DATABASE_URL=your_database_url
SECRET_KEY=your_secret_key
ALGORITHM=ALGORITHM=HS256
ACCESS_TOKEN_EXPIRES_MINUTE=30


6. Run the Application
bash
uvicorn main:app --reload


Open the API documentation:

text
http://127.0.0.1:8000/docs

🚀 Deployment

The application is deployed on Render.

Live URL:

https://fast-api-todo-full-stack-app.onrender.com

Swagger documentation:

https://fast-api-todo-full-stack-app.onrender.com/docs

📖 API Documentation

Interactive API documentation is available through Swagger UI.

Explore FastAPI Swagger Documentation

You can explore endpoints, inspect request schemas, authenticate, and test API operations directly from your browser.

🤝 Contributing

Contributions are welcome!

Fork this repository.
Create a new feature branch.
Commit your changes.
Push your branch.
Submit a Pull Request.
📄 License

This project is available for educational and development purposes.

Developed with ❤️ using Python and FastAPI.