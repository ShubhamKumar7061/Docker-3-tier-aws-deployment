# Docker 3-Tier AWS Deployment

A production-ready 3-tier web application deployed using Docker Compose on AWS EC2. This application demonstrates a complete full-stack architecture with a PostgreSQL database, Flask backend API, and a modern frontend interface.

## 🏗️ Architecture

This application follows a modern 3-tier architecture:

```mermaid
graph TB
    subgraph "Client Layer"
        Client[Web Browser]
    end

    subgraph "Docker Network: sample_network"
        subgraph "Frontend Layer"
            Frontend[Nginx Server<br/>Port: 8080<br/>Image: nginx:alpine]
            HTML[HTML/CSS/JS Files]
            Frontend --> HTML
        end

        subgraph "Backend Layer"
            Backend[Flask API<br/>Port: 5000<br/>Image: python:3.9-alpine]
            API[REST API Endpoints<br/>/health<br/>/users<br/>/message]
            Logs[Application Logs<br/>/app/logs/app.log]
            Backend --> API
            Backend --> Logs
        end

        subgraph "Database Layer"
            DB[(PostgreSQL<br/>Port: 5432<br/>Image: postgres:alpine)]
            Volume[Docker Volume<br/>pgdata]
            DB --> Volume
        end
    end

    Client -->|HTTP :8080| Frontend
    Frontend -->|API Calls :5000| Backend
    Backend -->|SQL Queries| DB

    style Client fill:#e1f5ff
    style Frontend fill:#fff4e6
    style Backend fill:#e8f5e9
    style DB fill:#f3e5f5
    style Volume fill:#fce4ec
```

### Architecture Flow

1. **Client** → Makes HTTP requests to Frontend (Port 8080)
2. **Frontend** → Serves static files and makes API calls to Backend (Port 5000)
3. **Backend** → Processes requests and queries Database (Port 5432)
4. **Database** → Stores data persistently in Docker volume

## � Screenshots

### Architecture Diagram

![Architecture Diagram](screenshorts/s1orig.png)

### Application Interface

> **Note**: Add screenshots of your running application here:
>
> - Frontend user interface
> - User management dashboard
> - API response examples
> - Docker containers running

**Example structure:**

```
screenshorts/
├── s1orig.png          # Architecture diagram
├── frontend.png        # Frontend UI screenshot
├── user-list.png       # User list view
├── docker-ps.png       # Docker containers status
└── api-response.png    # API response example
```

## �📦 Components

### Frontend

- **Technology**: Nginx serving static files
- **Port**: 8080
- **Features**:
  - User management interface
  - Add new users with name and email
  - View all users from database
  - Modern, responsive design
  - Environment variable injection

### Backend

- **Technology**: Python Flask REST API
- **Port**: 5000
- **Features**:
  - RESTful API endpoints
  - SQLAlchemy ORM for database operations
  - CORS enabled for cross-origin requests
  - Health check endpoint
  - Logging to file and console
  - Automatic database connection retry

### Database

- **Technology**: PostgreSQL
- **Port**: 5432 (internal only)
- **Features**:
  - Persistent data storage with Docker volumes
  - User table with id, name, and email fields
  - Health checks for container orchestration

## 🚀 Quick Start on EC2

### Prerequisites

- AWS EC2 instance (Amazon Linux 2 or Amazon Linux 2023)
- Minimum 2GB RAM, 10GB storage
- SSH access to EC2 instance
- Security Group configured (see below)

### Step 1: Connect to EC2

```bash
ssh -i your-key.pem ec2-user@<your-ec2-public-ip>
```

### Step 2: Clone Repository

```bash
cd ~
git clone <your-repository-url> docker-app
cd docker-app
```

### Step 3: Run Setup Script

```bash
sudo bash setup-ec2.sh
```

This installs:

- Docker Engine
- Docker Compose
- Git
- Essential utilities (curl, wget, vim)

### Step 4: Logout and Login

```bash
exit
# Reconnect to EC2
ssh -i your-key.pem ec2-user@<your-ec2-public-ip>
cd docker-app
```

### Step 5: Start the Application

```bash
docker-compose up -d
```

### Step 6: Access the Application

- **Frontend**: `http://<ec2-public-ip>:8080`
- **Backend API**: `http://<ec2-public-ip>:5000`

## 🛠️ Project Structure

```
Docker-3-tier_aws_deployment/
├── backend/
│   ├── app.py                 # Flask application with API endpoints
│   ├── requirements.txt       # Python dependencies
│   ├── Dockerfile            # Backend container configuration
│   ├── .env                  # Backend environment variables
│   ├── .dockerignore         # Docker ignore file
│   └── .gitignore            # Git ignore file
│
├── frontend/
│   ├── index.html            # Main HTML page
│   ├── script.js             # JavaScript for API calls
│   ├── styles.css            # CSS styling
│   ├── nginx.conf            # Nginx server configuration
│   ├── env.sh                # Environment variable injection script
│   ├── Dockerfile            # Frontend container configuration
│   ├── .env                  # Frontend environment variables
│   └── .dockerignore         # Docker ignore file
│
├── .github/
│   └── workflows/
│       └── cicd.yml          # CI/CD pipeline configuration
│
├── docker-compose.yml        # Multi-container orchestration
├── .env                      # Main environment variables
├── .gitignore               # Git ignore file
├── setup-ec2.sh             # EC2 installation script
└── README.md                # This file
```

## 🔧 Configuration

### Environment Variables

**Main `.env` file:**

```env
POSTGRES_USER=user
POSTGRES_PASSWORD=password
POSTGRES_DB=myapp
DATABASE_URL=postgresql://user:password@db:5432/myapp
LOG_FILE_PATH=./backend/logs/
```

### Docker Compose Services

| Service  | Image             | Port | Volume              | Description   |
| -------- | ----------------- | ---- | ------------------- | ------------- |
| frontend | nginx:alpine      | 8080 | -                   | Web interface |
| backend  | python:3.9-alpine | 5000 | ./backend/logs      | REST API      |
| db       | postgres:alpine   | 5432 | pgdata (persistent) | Database      |

## 📡 API Endpoints

### Health Check

```bash
GET /health
Response: {"status": "healthy"}
```

### Get Message

```bash
GET /message
Response: {"message": "Manage your backend data efficiently."}
```

### Get All Users

```bash
GET /users
Response: [
  {"id": 1, "name": "John Doe", "email": "john@example.com"},
  {"id": 2, "name": "Jane Smith", "email": "jane@example.com"}
]
```

### Add New User

```bash
POST /users
Content-Type: application/json
Body: {"name": "John Doe", "email": "john@example.com"}
Response: {"id": 1, "name": "John Doe", "email": "john@example.com"}
```

## 🐳 Docker Commands

### Start Application

```bash
docker-compose up -d
```

### Stop Application

```bash
docker-compose down
```

### View Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f db
```

### Check Status

```bash
docker-compose ps
```

### Rebuild Containers

```bash
docker-compose up -d --build
```

### Access Container Shell

```bash
# Backend
docker-compose exec backend sh

# Database
docker-compose exec db psql -U user myapp

# Frontend
docker-compose exec frontend sh
```

## 🔒 Security Configuration

### EC2 Security Group Rules

| Type       | Protocol | Port Range | Source    | Description        |
| ---------- | -------- | ---------- | --------- | ------------------ |
| SSH        | TCP      | 22         | Your IP   | SSH access         |
| Custom TCP | TCP      | 8080       | 0.0.0.0/0 | Frontend access    |
| Custom TCP | TCP      | 5000       | 0.0.0.0/0 | Backend API access |

**Important Notes:**

- Port 5432 (PostgreSQL) should **NOT** be exposed publicly
- Consider restricting ports 8080 and 5000 to specific IPs in production
- Use HTTPS with SSL/TLS certificates in production
- Change default database credentials in `.env` file

## 🧪 Testing

### Test Backend API

```bash
# Health check
curl http://localhost:5000/health

# Get users
curl http://localhost:5000/users

# Add user
curl -X POST http://localhost:5000/users \
  -H "Content-Type: application/json" \
  -d '{"name":"Test User","email":"test@example.com"}'
```

### Test Frontend

```bash
curl http://localhost:8080
```

### Test Database Connection

```bash
docker-compose exec db pg_isready -U user
```

## 📊 Monitoring & Logs

### View Container Stats

```bash
docker stats
```

### View Application Logs

```bash
# Backend logs (from file)
docker-compose exec backend cat /app/logs/app.log

# Real-time logs
docker-compose logs -f backend
```

### Check Container Health

```bash
docker-compose ps
```

## 🔄 Updates & Maintenance

### Update Application Code

```bash
git pull origin main
docker-compose down
docker-compose up -d --build
```

### Backup Database

```bash
docker-compose exec db pg_dump -U user myapp > backup_$(date +%Y%m%d_%H%M%S).sql
```

### Restore Database

```bash
cat backup_20260116_143000.sql | docker-compose exec -T db psql -U user myapp
```

### Clean Up Docker Resources

```bash
# Remove stopped containers
docker container prune -f

# Remove unused images
docker image prune -f

# Remove unused volumes
docker volume prune -f

# Complete cleanup
docker system prune -a --volumes
```

## 🐛 Troubleshooting

### Containers Not Starting

```bash
# Check logs
docker-compose logs

# Check specific service
docker-compose logs backend

# Rebuild from scratch
docker-compose down -v
docker-compose up -d --build
```

### Database Connection Issues

```bash
# Check database is running
docker-compose ps db

# Check database logs
docker-compose logs db

# Test connection
docker-compose exec db pg_isready -U user
```

### Port Already in Use

```bash
# Check what's using the port
sudo netstat -tulpn | grep :8080
sudo netstat -tulpn | grep :5000

# Kill the process or change port in docker-compose.yml
```

### Permission Denied Errors

```bash
# Fix ownership
sudo chown -R ec2-user:ec2-user ~/docker-app

# Fix permissions
chmod -R 755 ~/docker-app
```

### Frontend Can't Connect to Backend

1. Check backend is running: `docker-compose ps backend`
2. Check backend logs: `docker-compose logs backend`
3. Verify network: `docker network ls`
4. Check browser console for CORS errors

## 📈 Performance Optimization

### For Production:

1. Use multi-stage Docker builds to reduce image size
2. Implement Redis for caching
3. Use Nginx as reverse proxy for backend
4. Enable gzip compression in Nginx
5. Set up database connection pooling
6. Implement rate limiting
7. Use environment-specific configurations

## 🙏 Acknowledgments

- **Docker** - Containerization platform
- **Flask** - Python web framework
- **PostgreSQL** - Relational database
- **Nginx** - Web server and reverse proxy
- **AWS EC2** - Cloud computing platform

## 📞 Support

For issues and questions:

1. Check the troubleshooting section above
2. Review Docker logs: `docker-compose logs`
3. Check backend logs: `docker-compose exec backend cat /app/logs/app.log`
4. Verify environment variables in `.env` files

## 🔗 Useful Links

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Nginx Documentation](https://nginx.org/en/docs/)
- [AWS EC2 Documentation](https://docs.aws.amazon.com/ec2/)

---
