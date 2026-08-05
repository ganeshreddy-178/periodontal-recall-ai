# 🗄️ Database — MySQL Schema

**Technology:** MySQL 8.0, SQLAlchemy ORM

## What This Folder Contains
Complete MySQL database schema for Periodontal Recall AI.

## Tables
| Table | Description |
|-------|-------------|
| `users` | Dentist / Staff / Admin accounts with JWT auth |
| `patients` | Patient demographics and risk factors |
| `predictions` | AI assessment results (CNN + clinical + fused) |
| `recall_reminders` | Scheduled recall dates with status tracking |
| `model_versions` | CNN model registry with accuracy metadata |
| `audit_logs` | JSON-detail audit trail for all user actions |

## Setup
```sql
mysql -u root -p < database/schema.sql
```

This creates the database, all 6 tables, indexes, constraints, and seeds the default model version record.
