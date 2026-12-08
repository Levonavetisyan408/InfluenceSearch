# InfluenceSearch

**InfluenceSearch** is a web application designed to search and explore influencer-related information. The project combines application development with DevOps practices to automate infrastructure provisioning, application deployment, and service management.

The project demonstrates containerization, Infrastructure as Code (IaC), configuration management, and CI/CD automation.

## Architecture

The project uses the following technologies:

| Technology | Purpose |
|---|---|
| Python | Backend application development |
| Docker | Application containerization |
| Docker Compose | Multi-container orchestration |
| Nginx | Reverse proxy |
| PostgreSQL | Database |
| Adminer | Database management |
| Terraform | AWS infrastructure provisioning |
| Ansible | Server configuration and application deployment |
| GitHub Actions | CI/CD automation |
| AWS EC2 | Application hosting |
| AWS Application Load Balancer | Traffic distribution |

## Project Structure

```text
InfluenceSearch/
│
├── .github/
│   └── workflows/       # GitHub Actions workflows
│
├── ansible/             # Configuration management
│
├── terraform/           # AWS infrastructure as code
│
├── web/                 # Application source code
│
├── docker-compose.yml   # Multi-container configuration
│
└── nginx.conf           # Nginx reverse proxy configuration
```

## Technologies and Implementation

### Docker & Docker Compose

The application is containerized using Docker and Docker Compose.

The Compose configuration includes:

- **Backend:** Application service running on port 1900.
- **PostgreSQL:** Database service with persistent storage.
- **Adminer:** Web-based database management interface.
- **Nginx:** Reverse proxy routing incoming HTTP traffic to application services.

Start the application locally:

```bash
git clone https://github.com/Levonavetisyan408/InfluenceSearch.git

cd InfluenceSearch

docker compose up -d --build
```

Check running containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f
```

Stop the application:

```bash
docker compose down
```

### Terraform – Infrastructure as Code

Terraform is used to provision AWS infrastructure.

The infrastructure includes:

- EC2 instances for application hosting.
- Security groups for network access control.
- Application Load Balancer.
- Target groups for routing traffic to EC2 instances.

Infrastructure is managed through Terraform configuration files.

### Ansible – Configuration Management

Ansible automates the configuration and deployment of the application on AWS EC2 instances.

The deployment process includes:

- Dynamic AWS EC2 inventory.
- Remote server configuration over SSH.
- Docker installation and configuration.
- Application deployment from GitHub.

### GitHub Actions – CI/CD

GitHub Actions automates infrastructure management and application deployment.

The repository includes workflows for:

- Terraform infrastructure provisioning.
- Terraform infrastructure destruction.
- Ansible-based application deployment.

Terraform remote state is stored in an AWS S3 bucket, allowing infrastructure state to be shared between local development and GitHub Actions.

## Deployment Workflow

The general deployment process:

1. Terraform provisions the required AWS infrastructure.
2. AWS EC2 instances are created.
3. Ansible discovers running instances through dynamic inventory.
4. Ansible configures the servers and installs Docker.
5. The application is deployed from the GitHub repository.
6. GitHub Actions automates the deployment process.

## Prerequisites

To run and work with this project, you will need:

- Docker
- Docker Compose
- Terraform
- Ansible
- AWS account (for cloud deployment)
- AWS CLI
- Git

## Configuration

Configure the required AWS credentials and GitHub Actions repository secrets before running the deployment workflows.

**Security note:** Never commit AWS credentials, API keys, private SSH keys, or other sensitive information to the repository.

Use environment variables and GitHub Actions Secrets to manage sensitive configuration.

## Project Status

The project is available as source code on GitHub.

AWS infrastructure is provisioned on demand using Terraform and can be destroyed when no longer needed to avoid unnecessary cloud costs.

The application can also be deployed locally using Docker Compose without requiring an active AWS environment.

## Project Goals

This project was developed to gain practical experience with:

- Containerizing applications with Docker.
- Managing multi-container applications with Docker Compose.
- Provisioning cloud infrastructure using Terraform.
- Automating server configuration with Ansible.
- Building CI/CD workflows using GitHub Actions.
- Deploying applications on AWS.
- Managing infrastructure through Infrastructure as Code.

## Author

**Levon Avetisyan**

GitHub: [@Levonavetisyan408](https://github.com/Levonavetisyan408)

Project: [InfluenceSearch](https://github.com/Levonavetisyan408/InfluenceSearch)
