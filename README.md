# Video Management API

A Django REST API application for managing videos, likes, and user statistics.

## Features

- **Video Management**: Create, view, and manage videos with different quality versions
- **Like System**: Users can like/unlike published videos with concurrency safety
- **User Statistics**: Staff-only endpoints for viewing user statistics
- **Role-based Access**: Different permissions for unauthenticated, authenticated, and staff users
- **Admin Interface**: Full admin panel for content management

## Models

### Video
- `owner`: User who owns the video
- `name`: Video title
- `is_published`: Publication status
- `total_likes`: Denormalized like count
- `created_at`: Creation timestamp

### VideoFile
- `video`: Associated video
- `file`: Video file (mp4, avi, mov)
- `quality`: HD, FHD, or UHD

### Like
- `video`: Liked video
- `user`: User who liked
- `created_at`: Like timestamp

## API Endpoints

### Video Endpoints
- `GET /api/v1/videos/` - List videos (paginated)
- `GET /api/v1/videos/{id}/` - Get specific video
- `GET /api/v1/videos/ids/` - Get published video IDs (staff only)
- `GET /api/v1/videos/statistics-subquery/` - User stats via subquery (staff only)
- `GET /api/v1/videos/statistics-group-by/` - User stats via group by (staff only)

### Like Endpoints
- `POST /api/v1/likes/{video_id}/` - Toggle like for video

## Access Control

- **Unauthenticated users**: Can only view published videos
- **Authenticated users**: Can view published videos + their own videos
- **Staff users**: Can view all videos and access statistics

## Setup

### Prerequisites
- Python 3.9+
- PostgreSQL
- Docker (optional)

### Local Development

1. Clone the repository
2. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. **Quick Start with PostgreSQL (Docker):**
   ```bash
   # Start the application with PostgreSQL
   docker-compose up --build
   
   # Run migrations
   docker-compose exec web python manage.py migrate
   
   # Create superuser
   docker-compose exec web python manage.py createsuperuser
   ```

5. **For local PostgreSQL setup:**
   - Install PostgreSQL locally
   - Update database settings in `config/settings.py`
   - Run migrations

### Docker Development

1. **Start the application:**
   ```bash
   docker-compose up --build
   ```

2. **Management commands:**
   ```bash
   # Run migrations
   docker-compose exec web python manage.py migrate
   
   # Create superuser
   docker-compose exec web python manage.py createsuperuser
   
   # Generate test data
   docker-compose exec web python manage.py generate_test_data
   
   # Demo ORM queries
   docker-compose exec web python manage.py demo_orm_queries
   ```

## Management Commands

### Generate Test Data
```bash
python manage.py generate_test_data --users 10000 --videos 100000
```

### Demo ORM Queries
```bash
python manage.py demo_orm_queries
```

## Database Queries

The application demonstrates various ORM queries:
- `all()`, `filter()`, `exclude()`
- `save()`, `defer()`, `only()`
- `values()`, `values_list()`
- `select_related()`, `prefetch_related()`
- `select_for_update()`, `get_or_create()`
- `count()`, `exists()`

## Concurrency Safety

The like system uses `select_for_update()` to prevent race conditions when multiple users like/unlike simultaneously.

## Statistics Endpoints

Two different approaches for user statistics:
1. **Subquery**: Uses `Subquery` and `OuterRef` for complex aggregation
2. **Group By**: Uses `Sum` with `group by` for simpler aggregation

Both return users with their total video likes, ordered by likes descending.

## PostgreSQL Setup

For detailed PostgreSQL setup instructions, see the project documentation or run:

```bash
# Using Docker (recommended)
docker-compose up --build

# Or install PostgreSQL locally and update settings.py
```

## License

This project is licensed under the MIT License.
