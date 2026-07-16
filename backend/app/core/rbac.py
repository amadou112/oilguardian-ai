"""Canonical role names for the platform. Seeded into the database; used as string
constants elsewhere so role checks don't rely on magic strings."""

SYSTEM_ADMINISTRATOR = "System Administrator"
EXECUTIVE = "Executive"
OPERATIONS_MANAGER = "Operations Manager"
FIELD_ENGINEER = "Field Engineer"
MAINTENANCE_ENGINEER = "Maintenance Engineer"
PIPELINE_INTEGRITY_ENGINEER = "Pipeline Integrity Engineer"
HSE_MANAGER = "HSE Manager"
ENVIRONMENTAL_SPECIALIST = "Environmental Specialist"
COMPLIANCE_OFFICER = "Compliance Officer"
PRODUCTION_ANALYST = "Production Analyst"
SUPPLY_CHAIN_MANAGER = "Supply Chain Manager"
FIELD_TECHNICIAN = "Field Technician"
AUDITOR = "Auditor"
READ_ONLY_VIEWER = "Read-Only Viewer"

ALL_ROLES = [
    SYSTEM_ADMINISTRATOR,
    EXECUTIVE,
    OPERATIONS_MANAGER,
    FIELD_ENGINEER,
    MAINTENANCE_ENGINEER,
    PIPELINE_INTEGRITY_ENGINEER,
    HSE_MANAGER,
    ENVIRONMENTAL_SPECIALIST,
    COMPLIANCE_OFFICER,
    PRODUCTION_ANALYST,
    SUPPLY_CHAIN_MANAGER,
    FIELD_TECHNICIAN,
    AUDITOR,
    READ_ONLY_VIEWER,
]
