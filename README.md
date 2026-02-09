# Survivalful Backend

A Flask-based backend API for the Survivalful blog platform, featuring AI-powered article generation, user management, and automated content publishing.

## Features

- 🤖 **AI Article Generation**: Automated blog post creation using OpenAI and LangChain
- 📝 **Blog Management**: CRUD operations for blog posts, categories, and subscribers
- 👥 **User Authentication**: JWT-based authentication system
- 📧 **Email Notifications**: Automated email sending via Gmail API
- ⏰ **Scheduled Tasks**: Automated article generation and publishing using APScheduler
- 🗄️ **Database**: SQLAlchemy with Alembic migrations
- 🔒 **Security**: Bcrypt password hashing and JWT tokens

## Tech Stack

- **Framework**: Flask 2.2.5
- **Database**: SQLAlchemy with PostgreSQL support
- **Migrations**: Alembic
- **Authentication**: Flask-Bcrypt, PyJWT
- **AI/ML**: OpenAI API, LangChain
- **Scheduling**: APScheduler
- **Email**: Gmail API
- **Other**: Flask-CORS, python-dotenv

## Prerequisites

- Python 3.8+
- PostgreSQL (or SQLite for development)
- Google Cloud Project with Gmail API enabled (for email functionality)
- OpenAI API key (for article generation)

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd survivalful-backend
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the `survivalful-backend/survivalful-backend/backend/` directory with the following variables:
   ```env
   FLASK_DEBUG=development
   DATABASE_URL=postgresql://user:password@localhost/survivalful_db
   JWT_SECRET_KEY=your-secret-key-here
   OPENAI_API_KEY=your-openai-api-key
   GOOGLE_API_KEY=your-google-api-key
   ```

5. **Set up Google API credentials**
   
   - Download your OAuth 2.0 client credentials from Google Cloud Console
   - Place the `client_secret_*.json` file in the `survivalful-backend/survivalful-backend/backend/` directory
   - The `token.json` file will be generated automatically on first run

6. **Initialize the database**
   ```bash
   cd survivalful-backend/survivalful-backend/backend
   python manage.py db init
   python manage.py db migrate
   python manage.py db upgrade
   ```

## Running the Application

1. **Navigate to the backend directory**
   ```bash
   cd survivalful-backend/survivalful-backend/backend
   ```

2. **Run the application**
   ```bash
   python run.py
   ```

   The server will start on `http://0.0.0.0:5021`

## API Endpoints

### Users
- `POST /api/v1/users/register` - Register a new user
- `POST /api/v1/users/login` - User login
- `GET /api/v1/users/<id>` - Get user by ID
- `PUT /api/v1/users/<id>` - Update user
- `DELETE /api/v1/users/<id>` - Delete user

### Blog Posts
- `GET /api/v1/blogposts` - Get all blog posts
- `GET /api/v1/blogposts/<id>` - Get blog post by ID
- `POST /api/v1/blogposts` - Create new blog post
- `PUT /api/v1/blogposts/<id>` - Update blog post
- `DELETE /api/v1/blogposts/<id>` - Delete blog post

### Categories
- `GET /api/v1/categories` - Get all categories
- `GET /api/v1/categories/<id>` - Get category by ID
- `POST /api/v1/categories` - Create new category
- `PUT /api/v1/categories/<id>` - Update category
- `DELETE /api/v1/categories/<id>` - Delete category

### Subscribers
- `GET /api/v1/subscribers` - Get all subscribers
- `POST /api/v1/subscribers` - Add new subscriber
- `DELETE /api/v1/subscribers/<id>` - Remove subscriber

### Utility
- `GET /api/v1/get_server_time` - Get server time
- `POST /api/v1/contact_us/<user>/<email>/<content>` - Send contact form email

## Project Structure

```
survivalful-backend/
├── survivalful-backend/
│   └── survivalful-backend/
│       └── backend/
│           ├── src/
│           │   ├── app.py              # Flask application factory
│           │   ├── config.py           # Configuration classes
│           │   ├── models/             # Database models
│           │   │   ├── UserModel.py
│           │   │   ├── BlogpostModel.py
│           │   │   ├── CategoryModel.py
│           │   │   └── SubscriberModel.py
│           │   ├── views/              # API endpoints
│           │   │   ├── UserView.py
│           │   │   ├── BlogpostView.py
│           │   │   ├── CategoryView.py
│           │   │   └── SubscriberView.py
│           │   └── shared/
│           │       └── Authentication.py
│           ├── article_ai/             # AI article generation
│           │   ├── article_writer.py
│           │   └── prompt_templates.py
│           ├── database/               # CSV data files
│           ├── migrations/             # Alembic migrations
│           ├── manage.py               # Database management
│           ├── run.py                  # Application entry point
│           └── requirements.txt        # Python dependencies
├── requirements.txt
└── README.md
```

## Scheduled Tasks

The application includes automated tasks:

- **Article Generation**: Creates new blog posts every 72 hours
- **Email Sending**: Can be configured to send daily articles to subscribers (currently commented out)

## Development

### Database Migrations

```bash
# Create a new migration
python manage.py db migrate -m "Description of changes"

# Apply migrations
python manage.py db upgrade

# Rollback migration
python manage.py db downgrade
```

### Code Style

The project uses:
- `black` for code formatting
- `isort` for import sorting
- `pylint` for linting

## Security Notes

- Never commit `.env` files or API credentials
- Keep `client_secret_*.json` and `token.json` files secure
- Use strong `JWT_SECRET_KEY` values in production
- Regularly rotate API keys and credentials

## License

See LICENSE file for details.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

For issues and questions, please open an issue on the repository.
