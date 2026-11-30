# Password Manager

A self-hosted password manager project built with Python and FastAPI. The application is intended to provide user authentication and a personal vault for storing account credentials.

The project explores backend development, database integration, authentication, password hashing and encrypted credential storage.

> **Development status:** Work in progress. This is an educational project and should not be used to store real passwords or sensitive credentials.

## Features

The current implementation includes the foundations for:

- **User registration** – create an account using a username and password.
- **Password hashing** – hash user passwords using bcrypt rather than storing them in plaintext.
- **User authentication** – authenticate users and issue JWT access tokens.
- **Credential storage** – associate stored credentials with individual user accounts.
- **Credential encryption** – the vault implementation is designed to encrypt stored passwords before database insertion.
- **Database persistence** – store user accounts and credentials using SQLite and SQLAlchemy.

Some functionality is still incomplete and requires further integration and testing.

## Technology Stack

| Component | Technology |
|---|---|
| Backend API | Python, FastAPI |
| Database ORM | SQLAlchemy |
| Database | SQLite |
| Authentication | JSON Web Tokens (JWT) |
| Password hashing | bcrypt |
| Frontend | Not included in the currently inspected repository snapshot |

## Architecture

The backend is organised into separate modules:

```text
app/
├── core/
│   └── database.py       # Database connection and sessions
├── models/
│   ├── user.py           # User database model
│   └── credentials.py    # Stored credentials model
├── routes/
│   ├── users.py          # User registration
│   ├── auth_routes.py    # Authentication
│   └── vault.py          # Credential management
├── utils/
│   └── security.py       # Password hashing and verification
└── main.py               # FastAPI application entry point
```

### Authentication

Users register with a username and password. The password is processed using bcrypt, and the resulting hash is stored in the database.

During authentication, the application verifies the supplied password and is intended to issue a JWT access token.

### Credential Vault

Credentials are associated with their owner through a database relationship.

Each credential record is designed to contain:

- Service name
- Account username
- Encrypted password
- Encryption nonce

The intention is to avoid storing account passwords directly as plaintext in the database.

## Database

The application currently uses SQLite with SQLAlchemy.

Two main database entities are defined:

**Users**
- Unique user ID
- Username
- Password hash
- Salt

**Credentials**
- Credential ID
- Owner ID
- Service name
- Account username
- Encrypted password
- Nonce

## Running the Project

The intended development entry point is:

```bash
uvicorn app.main:app --reload
```

Dependencies and application configuration still need to be consolidated before this command can be considered a verified setup procedure.

## Security Considerations

Security is a central part of this project. The implementation explores several relevant concepts:

- Secure password hashing with bcrypt.
- Token-based authentication with JWT.
- Separation of user authentication from stored account credentials.
- Encrypted storage of credential passwords.

However, password hashing and credential encryption solve different problems. bcrypt protects user authentication passwords; it does not encrypt the passwords stored in the vault.

The encryption implementation, key management, authentication flow and access controls require further review before the application can be considered safe for real-world use.

## Project Goals

The project provides practical experience with:

- Designing REST APIs with FastAPI.
- Structuring a Python backend into modular components.
- Working with relational databases and SQLAlchemy.
- Implementing authentication and authorisation.
- Applying password hashing and encryption concepts.
- Developing and testing security-sensitive application functionality.

---

**Disclaimer:** This project is intended for educational and development purposes. Do not use it to store real credentials until the security implementation has been completed and independently reviewed.
