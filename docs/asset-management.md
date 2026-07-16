# Asset Management API

The first asset-management vertical slice is available at `/api/v1/assets`.
All reads and writes are scoped to the authenticated user's organization, and
soft-deleted assets are excluded from normal queries.

## Access

- Any authenticated role may list and view assets.
- System Administrators, Operations Managers, Field Engineers, and Maintenance
  Engineers may create and update assets.
- Only System Administrators and Operations Managers may soft-delete assets.

Create, update, and delete operations write immutable activity-log records.
Asset codes are unique within an organization. Health and risk scores use a
validated 0–100 scale. All included examples and seed data must remain fictional.

AI recommendations are stored only as reviewable advisory text; this API does
not execute equipment actions or bypass human approval.
