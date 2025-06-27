# Employee of the Week Application

## Overview

This is a Flask-based web application for selecting and celebrating "Employee of the Week" within a team. The application provides an interactive interface for randomly selecting winners from a team roster, managing team members, and displaying achievement quotes. It features a modern Bootstrap UI with confetti animations and trophy graphics to create an engaging experience.

## System Architecture

### Frontend Architecture
- **HTML Templates**: Jinja2 templating with Bootstrap for responsive UI
- **CSS Framework**: Bootstrap with custom styling for trophy animations and background patterns
- **JavaScript**: Vanilla JavaScript for interactive features including:
  - Animated winner selection with random name cycling
  - Confetti animations using canvas-confetti library
  - Dynamic team member management
  - Tab-based navigation

### Backend Architecture
- **Web Framework**: Flask (Python) providing RESTful endpoints
- **Application Structure**: Simple MVC pattern with separation of concerns
- **Data Storage**: In-memory storage for employees and winners history
- **Entry Points**: 
  - `main.py` - Application entry point for development
  - `app.py` - Core Flask application with routes and business logic

### Deployment Strategy
- **Platform**: Replit with autoscale deployment target
- **WSGI Server**: Gunicorn for production serving
- **Port Configuration**: Internal port 5000, external port 80
- **Process Management**: Parallel workflow execution with automatic package installation

## Key Components

### Core Application (`app.py`)
- **Route Handlers**: 
  - `GET /` - Main application interface
  - `POST /update_team` - Team member management API
- **Data Models**: 
  - Predefined employee list with 10 team members
  - Winners history tracking
  - 16 pre-written achievement quotes for personality

### Frontend Components
- **Winner Selection Interface**: Interactive button triggering animated selection process
- **Team Management Panel**: Add/remove team members with real-time updates
- **Visual Effects**: Trophy icons with golden gradient effects and hover animations

### Static Assets
- **CSS**: Custom styling with trophy animations and shield background pattern
- **JavaScript**: Interactive features including confetti celebrations and selection animations
- **Images**: Background pattern assets (shield-pattern.png referenced but not present)

## Data Flow

1. **Initial Load**: Flask serves the main template with current employee list and winners history
2. **Winner Selection**: 
   - Frontend triggers animated selection process
   - Random selection from current employee roster
   - Confetti animation celebration
   - Achievement quote assignment
3. **Team Updates**: 
   - POST requests to `/update_team` endpoint
   - In-memory employee list updates
   - Real-time UI synchronization

## External Dependencies

### Python Dependencies
- **Flask 3.1.0**: Web framework for routing and templating
- **Flask-SQLAlchemy 3.1.1**: ORM support (configured but not actively used)
- **Gunicorn 23.0.0**: Production WSGI server
- **PostgreSQL dependencies**: psycopg2-binary (configured for future database integration)
- **Email validation**: email-validator for potential future features

### Frontend Dependencies
- **Bootstrap**: CSS framework via CDN for responsive design
- **Bootstrap Icons**: Icon library for trophy and UI elements
- **Canvas Confetti 1.9.3**: Animation library for celebration effects

### Development Environment
- **Python 3.11**: Runtime environment
- **Node.js 20**: For frontend package management
- **PostgreSQL**: Database system (configured but not connected)

## Deployment Strategy

### Development
- Local development server on port 5000 with debug mode enabled
- Hot reload functionality for rapid development iteration

### Production
- Gunicorn WSGI server binding to 0.0.0.0:5000
- Autoscale deployment target for traffic handling
- Parallel workflow execution with dependency management
- Port mapping from internal 5000 to external 80

### Infrastructure
- Replit platform with Nix package management
- PostgreSQL and OpenSSL system dependencies pre-configured
- Multi-language support (Python + Node.js) for full-stack development

## Changelog
```
Changelog:
- June 27, 2025. Initial setup
```

## User Preferences
```
Preferred communication style: Simple, everyday language.
```