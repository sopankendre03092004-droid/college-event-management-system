# College Event Management System – AWS DevOps Project

## Project Overview

A College Event Management web application developed using Python Flask, HTML, CSS and SQLite, deployed on AWS EC2 with automated deployment using GitHub Actions.

The project demonstrates cloud hosting, Linux server administration, reverse proxy configuration and CI/CD automation.

## Architecture

![AWS DevOps Architecture](architecture/aws-devops-architecture.png)

## Technology Stack

- AWS EC2 – Cloud hosting
- Ubuntu Linux – Server operating system
- Python Flask – Web application framework
- SQLite – Database
- Nginx – Reverse proxy
- Gunicorn – WSGI application server
- Git and GitHub – Version control
- GitHub Actions – CI/CD automation
- Self-hosted GitHub Actions Runner – Executes deployment jobs on EC2

## Application Features

- Add and manage college events.
- View registered events.
- Display total event count.
- Display total event budget.
- Store event information in SQLite.

## Deployment Workflow

1. Developer updates application code.
2. Code is pushed to the GitHub main branch.
3. GitHub Actions triggers the deployment workflow.
4. The EC2 self-hosted runner executes deployment commands.
5. Latest code is pulled from GitHub.
6. Gunicorn service is restarted.
7. Updated application becomes available through Nginx.

## Screenshots

### Live Application
![Live Dashboard](screenshots/live-dashboard.png)

### AWS EC2
![AWS EC2](screenshots/aws-ec2.png)

### Nginx
![Nginx Status](screenshots/nginx-status.png)

### Gunicorn
![Gunicorn Status](screenshots/gunicorn-status.png)

### GitHub Repository
![GitHub Repository](screenshots/github-repository.png)

### Self-hosted Runner
![Self Hosted Runner](screenshots/self-hosted-runner.png)

### Successful GitHub Actions Deployment
![GitHub Actions](screenshots/github-actions-success.png)

### Database Persistence
![Event Persistence](screenshots/event-persistence.png)

## Project Deployment

The Flask application is hosted on AWS EC2 and served through Nginx and Gunicorn.

The GitHub Actions workflow automates deployment whenever code is pushed to the main branch.

## Key Learning Outcomes

- AWS EC2 provisioning and Linux administration.
- Deploying Flask applications on cloud infrastructure.
- Configuring Nginx and Gunicorn.
- Implementing GitHub Actions CI/CD.
- Configuring and managing a self-hosted runner.
- Monitoring application and system services.

## Author

College Event Management System – AWS DevOps Deployment Project.

**Note:** This is an educational portfolio project. Review security, backups and production requirements before using it for real college operations.