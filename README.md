# ATRISI Community Platform

A researcher collaboration platform for the ATRISI community, built with Next.js, FastAPI, and PostgreSQL.

## Features

- **Researcher Profiles**: ORCID integration with PBAR vector visualization
- **Research Artifacts**: Import and manage research papers with PBAR methodology
- **Community Features**: Comments, validations, and peer review system
- **Mentorship Market**: Connect researchers with mentors
- **PBAR Visualization**: Interactive triangle charts for Practicality, Reproducibility, and Credibility

## Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **SQLAlchemy**: ORM for database operations
- **PostgreSQL**: Primary database
- **Alembic**: Database migrations
- **Pydantic**: Data validation

### Frontend
- **Next.js 14**: React framework with App Router
- **Tailwind CSS**: Utility-first CSS framework
- **shadcn/ui**: Modern component library
- **TanStack Query**: Data fetching and caching
- **Recharts**: Data visualization

## Project Structure

```
├── backend/                 # FastAPI backend
│   ├── models.py           # SQLAlchemy models
│   ├── schemas.py          # Pydantic schemas
│   ├── main.py             # FastAPI application
│   ├── database.py         # Database configuration
│   └── requirements.txt    # Python dependencies
├── frontend/               # Next.js frontend
│   ├── app/                # App Router pages
│   ├── components/         # React components
│   ├── lib/                # Utilities and API client
│   └── package.json        # Node.js dependencies
└── README.md              # This file
```

## Getting Started

### Prerequisites

- Python 3.8+
- Node.js 18+
- PostgreSQL 12+
- pip and npm

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   ```bash
   cp env.example .env
   # Edit .env with your database credentials
   ```

5. **Run the backend**:
   ```bash
   python main.py
   ```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Set up environment variables**:
   ```bash
   cp env.example .env.local
   # Edit .env.local with your API URL
   ```

4. **Run the frontend**:
   ```bash
   npm run dev
   ```

The application will be available at `http://localhost:3000`

## API Endpoints

### Users
- `POST /api/users` - Create user
- `GET /api/users/{user_id}` - Get user by ID
- `PUT /api/users/{user_id}` - Update user
- `GET /api/users` - Search users

### Artifacts
- `POST /api/artifacts` - Create artifact
- `GET /api/artifacts/{artifact_id}` - Get artifact by ID
- `PUT /api/artifacts/{artifact_id}` - Update artifact
- `GET /api/artifacts` - Search artifacts
- `GET /api/artifacts/{artifact_id}/stats` - Get artifact statistics

### Comments
- `POST /api/comments` - Create comment
- `GET /api/artifacts/{artifact_id}/comments` - Get artifact comments

### Validations
- `POST /api/validations` - Create validation
- `GET /api/artifacts/{artifact_id}/validations` - Get artifact validations

## Database Schema

### Users
- `id` (UUID): Primary key
- `orcid_id` (String): ORCID identifier
- `name` (String): Full name
- `email` (String): Email address
- `expertise_tags` (Array): Research expertise areas
- `pbar_vector` (JSONB): PBAR scores {p, r, c}
- `mentorship_available` (Boolean): Mentorship availability
- `created_at` (DateTime): Creation timestamp
- `updated_at` (DateTime): Last update timestamp

### Artifacts
- `id` (UUID): Primary key
- `title` (String): Research title
- `abstract` (Text): Research abstract
- `doi` (String): DOI identifier
- `platform_submission_id` (String): Platform reference
- `pbar_vector` (JSONB): PBAR scores {p, r, c}
- `tags` (Array): Research tags
- `user_id` (UUID): Author reference
- `created_at` (DateTime): Creation timestamp
- `updated_at` (DateTime): Last update timestamp

### Comments
- `id` (UUID): Primary key
- `body` (Text): Comment content
- `artifact_id` (UUID): Artifact reference
- `author_id` (UUID): Author reference
- `parent_id` (UUID): Parent comment (for threading)
- `created_at` (DateTime): Creation timestamp

### Validations
- `id` (UUID): Primary key
- `artifact_id` (UUID): Artifact reference
- `reviewer_id` (UUID): Reviewer reference
- `verdict` (String): 'reproducible' or 'not_reproducible'
- `score` (Float): Validation score (0.0-1.0)
- `notes` (Text): Validation notes
- `created_at` (DateTime): Creation timestamp

## PBAR Methodology

The platform uses the PBAR (Practicality, Reproducibility, Credibility) methodology:

- **P (Practicality)**: How practical and applicable the research is
- **R (Reproducibility)**: How easily the research can be reproduced
- **C (Credibility)**: How credible and trustworthy the research is

Each dimension is scored from 0.0 to 1.0 and visualized in an equilateral triangle.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions, please contact the ATRISI team.
