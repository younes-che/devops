# Self-Hosted DevOps Infrastructure

## 1. Project Description

This project is a self-hosted infrastructure environment built with Docker and Docker Compose.

The goal is to deploy and manage multiple services on a single machine, make selected services publicly accessible through HTTPS, provide centralized authentication, monitor service availability and implement automated database backups.

The infrastructure runs on Ubuntu through WSL2 on Windows 11.

## 2. Project Information

**Public Application URL:**

https://hp-younes.tailf4afb2.ts.net/

**GitHub Repository:**

https://github.com/younes-che/devops

**Test Account:**

- Username: `lector`
- Access: Read-only access to the Personal Dashboard.
- Password: Provided separately through the private DigitAP submission.

The test account allows the evaluator to log in and view the Personal Dashboard.

## 3. Architecture

The infrastructure uses the following traffic flow:

Internet → Tailscale Funnel → Traefik → Docker Services

- **Tailscale Funnel:** Makes the infrastructure publicly accessible through HTTPS.
- **Traefik:** Reverse proxy that routes incoming requests to the correct services.
- **Docker Compose:** Manages the containers and their configuration.
- **PostgreSQL:** Database server for Authentik and the custom dashboard.
- **Authentik:** Centralized authentication using OpenID Connect (OIDC).

## 4. Technologies

- Docker
- Docker Compose
- Ubuntu / WSL2
- Traefik
- Tailscale Funnel
- Authentik
- PostgreSQL
- Python / Flask
- Nginx
- Uptime Kuma

## 5. Services

| Service | Description |
|---|---|
| Setup Website | Static homepage explaining the infrastructure |
| Traefik | Reverse proxy |
| Authentik | Centralized authentication |
| Personal Dashboard | Custom Flask application |
| PostgreSQL | Database server |
| Uptime Kuma | Service monitoring |
| Documentation | Static project documentation |
| Whoami | Diagnostic service showing request information |
| Database Backup | Automated PostgreSQL backups |

## 6. Public Access

The infrastructure is accessible through:

https://hp-younes.tailf4afb2.ts.net/

Public routes:

- `/` – Setup Website
- `/authentik/` – Authentik
- `/dashboard/` – Personal Dashboard
- `/docs/` – Project Documentation
- `/whoami/` – Whoami

The public URL is provided by Tailscale Funnel.

The host machine, Docker Desktop and Tailscale must be running for the services to remain accessible.

## 7. Installation and Startup

### Requirements

- Windows 11
- WSL2
- Ubuntu
- Docker Desktop
- Docker Compose
- Tailscale

### Startup

1. Start Docker Desktop.
2. Open Ubuntu (WSL2).
3. Navigate to the project directory:

   `cd ~/devops`

4. Create the environment configuration file:

   `cp .env.example .env`

5. Fill in the required environment variables in `.env`.
6. Start the containers:

   `docker compose up -d`

7. Check the container status:

   `docker compose ps`

8. Start Tailscale Funnel on the Windows host if it is not already running:

   `tailscale funnel --bg 80`

## 8. Environment Variables and Secrets

The project uses a `.env` file for configuration and sensitive values.

The `.env` file is intentionally excluded from Git and the submission ZIP.

An `.env.example` file is provided with the required variable names and example values.

Generate unique secrets and passwords before starting the infrastructure.

Never publish actual passwords, API keys or secret keys in the repository.

## 9. Authentication

Authentik provides centralized authentication for the custom Personal Dashboard.

The dashboard uses OpenID Connect (OIDC) to authenticate users through Authentik.

A user must be authenticated before accessing the dashboard.

The evaluator can use the provided `lector` account to access the Personal Dashboard.

## 10. Database and Backup Strategy

PostgreSQL stores the data for Authentik and the Personal Dashboard.

An automated backup container runs a backup script every 24 hours.

- PostgreSQL databases are exported using `pg_dump`.
- Backups are stored locally in the `backups/` directory.
- Backups older than seven days are automatically deleted.
- A database restore test was performed successfully for the Personal Dashboard.

**Limitation:** Backups are stored on the same machine. No off-site backup is configured.

## 11. Monitoring

Uptime Kuma monitors the availability of the infrastructure services.

It checks whether configured services are reachable and displays their status in its dashboard.

## 12. Manual Configuration

Some configuration steps must be performed manually:

- Initial Authentik administrator account creation.
- Authentik application and OIDC provider configuration.
- Creation of the dashboard test user.
- Configuration of Tailscale Funnel.
- Initial Uptime Kuma account and monitor configuration.

## 13. Security

- Services run in Docker containers.
- Traefik handles incoming HTTP traffic from Tailscale Funnel.
- Public access is provided through HTTPS.
- Authentik handles centralized authentication.
- Environment secrets are kept outside version control.
- The PostgreSQL database is not directly exposed to the internet.
- The Personal Dashboard requires authentication.

## 14. Repository and Submission

The complete source code and Git history are included in the submitted ZIP archive.

The ZIP includes the `.git` directory.

The actual `.env` file and runtime database files are excluded.

The evaluator can use the following information:

- **Application URL:** https://hp-younes.tailf4afb2.ts.net/
- **GitHub:** https://github.com/younes-che/devops
- **Username:** `lector`
- **Password:** 'lectordevops2627'
- **Permissions:** Read-only access to the Personal Dashboard.
