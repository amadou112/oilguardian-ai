# CLAUDE.md

## Project Name

**OilGuardian AI — AI-Powered Oil & Gas Operations Management Platform**

## Project Purpose

OilGuardian AI is an enterprise-grade, AI-powered platform for modernizing oil and gas operations. It centralizes production monitoring, pipeline integrity, predictive maintenance, worker safety, environmental compliance, incident management, asset intelligence, supply chain operations, and executive reporting.

The platform must demonstrate how artificial intelligence, retrieval-augmented generation, predictive analytics, geospatial intelligence, IoT data, and multi-agent workflows can support safer, more efficient, and more sustainable oil and gas operations.

This is a portfolio and demonstration project. Use only synthetic, simulated, anonymized, or publicly available data. Never use real confidential operational data, personally identifiable information, proprietary infrastructure details, or live production credentials.

---

# 1. Primary Business Objectives

The application must help oil and gas organizations:

1. Monitor oil fields, pipelines, facilities, wells, and equipment.
2. Detect operational anomalies and potential failures.
3. Predict maintenance needs before equipment breakdown.
4. Improve worker safety and incident response.
5. Track environmental risks, emissions, spills, and compliance.
6. Optimize production output and reduce downtime.
7. Centralize operational documents and regulatory guidance.
8. Generate executive dashboards, reports, and recommendations.
9. Improve asset lifecycle management.
10. Support secure, role-based decision-making across the organization.

---

# 2. Target Users

The platform should support the following roles:

- System Administrator
- Executive
- Operations Manager
- Field Engineer
- Maintenance Engineer
- Pipeline Integrity Engineer
- HSE Manager
- Environmental Specialist
- Compliance Officer
- Production Analyst
- Supply Chain Manager
- Field Technician
- Auditor
- Read-Only Viewer

All features must respect role-based access control.

---

# 3. Core Modules

## 3.1 Executive Command Center

Create an executive dashboard showing:

- Total production
- Production target versus actual
- Daily, weekly, and monthly output
- Facility availability
- Equipment health
- Open incidents
- Safety performance
- Environmental alerts
- Compliance score
- Maintenance backlog
- Operational costs
- Estimated production losses
- High-risk assets
- AI-generated executive briefing

Executives should be able to ask natural-language questions such as:

- What caused production losses this month?
- Which assets present the highest operational risk?
- What incidents require executive attention?
- Which facilities are below production targets?
- What maintenance actions should be prioritized?
- What environmental risks are increasing?

---

## 3.2 Asset Management

Support assets such as:

- Oil wells
- Gas wells
- Pipelines
- Pumps
- Compressors
- Valves
- Storage tanks
- Refineries
- Offshore platforms
- Drilling rigs
- Processing facilities
- Generators
- Vehicles
- Safety equipment
- Sensors
- Control systems

Each asset should include:

- Asset ID
- Asset name
- Asset type
- Location
- Facility
- Manufacturer
- Model
- Installation date
- Operational status
- Criticality
- Health score
- Last inspection date
- Next inspection date
- Maintenance history
- Linked incidents
- Linked work orders
- Sensor readings
- Risk score
- AI recommendations

---

## 3.3 Production Operations

Track:

- Oil production
- Gas production
- Water production
- Well output
- Facility throughput
- Production targets
- Production losses
- Downtime
- Flaring
- Injection rates
- Pressure
- Temperature
- Flow rate
- Equipment utilization

Include:

- Production trends
- Forecast versus actual
- Variance analysis
- Field-level and facility-level dashboards
- Production bottleneck identification
- AI production recommendations
- Daily production reports

---

## 3.4 Pipeline Integrity Management

Support:

- Pipeline registry
- Pipeline segments
- Pressure monitoring
- Flow monitoring
- Leak alerts
- Corrosion tracking
- Inspection history
- Pigging records
- Thickness measurements
- Right-of-way inspections
- Geospatial pipeline maps
- Risk-based inspection prioritization
- Emergency isolation zones
- Repair history

AI capabilities should include:

- Leak anomaly detection
- Corrosion-risk estimation
- Failure probability
- Inspection prioritization
- Pressure anomaly detection
- High-risk segment identification

Do not claim that AI output replaces professional engineering judgment.

---

## 3.5 Predictive Maintenance

Create predictive maintenance workflows for:

- Pumps
- Compressors
- Valves
- Motors
- Generators
- Drilling equipment
- Storage systems
- Processing equipment
- Pipeline components

The system should provide:

- Failure probability
- Estimated time to failure
- Asset health score
- Recommended maintenance action
- Recommended maintenance window
- Estimated downtime avoided
- Estimated cost avoided
- Model confidence
- Contributing factors
- Maintenance priority

Use synthetic time-series data for the demonstration.

---

## 3.6 Work Order Management

Support:

- Work order creation
- Preventive maintenance
- Corrective maintenance
- Emergency maintenance
- Assigned technician
- Priority
- Status
- Scheduled date
- Completion date
- Parts required
- Labor hours
- Cost
- Safety permit requirements
- Linked asset
- Linked incident
- AI-generated work instructions
- Completion evidence
- Supervisor approval

Statuses:

- Draft
- Submitted
- Approved
- Scheduled
- In Progress
- Blocked
- Completed
- Verified
- Closed
- Cancelled

---

## 3.7 HSE and Worker Safety

Support Health, Safety, and Environment workflows:

- Safety observations
- Near misses
- Injuries
- Unsafe conditions
- Unsafe acts
- Permit-to-work tracking
- PPE compliance
- Toolbox talks
- Safety inspections
- Emergency drills
- Corrective actions
- Safety training
- Safety performance indicators
- Lost-time incident tracking
- Root-cause analysis

AI should:

- Classify incidents
- Summarize safety reports
- Identify recurring hazards
- Recommend corrective actions
- Detect risk trends
- Generate safety briefings
- Highlight overdue actions

The AI must not provide medical diagnosis or replace qualified safety professionals.

---

## 3.8 Incident Management

Support incidents such as:

- Equipment failure
- Leak
- Spill
- Fire
- Explosion
- Injury
- Near miss
- Environmental release
- Security event
- Production interruption
- Transportation incident
- Compliance violation

Incident records should include:

- Incident ID
- Date and time
- Location
- Facility
- Severity
- Category
- Description
- Affected assets
- Injuries
- Environmental impact
- Production impact
- Immediate response
- Root cause
- Corrective actions
- Responsible owner
- Due dates
- Evidence
- Approval
- Closure status

AI capabilities:

- Severity recommendation
- Incident classification
- Narrative summarization
- Root-cause suggestion
- Similar-incident retrieval
- Corrective-action recommendation
- Executive notification draft
- Regulatory report draft

All AI recommendations must be reviewable and editable by authorized users.

---

## 3.9 Environmental Management

Track:

- Greenhouse-gas emissions
- Methane emissions
- Flaring
- Venting
- Spills
- Produced water
- Waste
- Soil impact
- Water impact
- Air-quality readings
- Remediation activities
- Environmental inspections
- Permit limits
- Environmental corrective actions

Provide:

- Environmental performance dashboards
- Emission trends
- Threshold alerts
- Spill-response tracking
- Compliance status
- AI-generated environmental summaries
- Forecasting of environmental risks

---

## 3.10 Compliance and Audit

Support:

- Regulatory obligations
- Internal policies
- Operating procedures
- Inspection requirements
- Permit requirements
- Compliance evidence
- Control owners
- Due dates
- Audit findings
- Remediation actions
- Compliance attestations
- Regulatory reporting

The compliance assistant may use RAG over:

- OSHA guidance
- EPA guidance
- PHMSA guidance
- API standards summaries
- Environmental regulations
- Internal synthetic policies
- Safety procedures
- Operating manuals
- Emergency response plans
- Maintenance procedures

Respect copyright and licensing. Store only permitted documents or document excerpts.

---

## 3.11 Document Intelligence and RAG

Create a secure knowledge assistant for:

- Standard operating procedures
- Maintenance manuals
- Safety manuals
- Emergency response plans
- Engineering specifications
- Inspection procedures
- Environmental policies
- Regulatory guidance
- Incident reports
- Audit findings
- Technical reports

RAG responses must:

1. Cite source documents.
2. Show relevant document title and section.
3. Distinguish sourced facts from AI interpretation.
4. State when evidence is insufficient.
5. Avoid inventing standards, limits, or procedures.
6. Respect user permissions.
7. Log retrieval and response metadata.

---

## 3.12 Supply Chain and Inventory

Support:

- Spare parts
- Critical inventory
- Purchase requisitions
- Purchase orders
- Suppliers
- Warehouses
- Stock levels
- Reorder points
- Lead times
- Equipment parts compatibility
- Shipment tracking
- Material reservations
- Emergency procurement

AI capabilities:

- Demand forecasting
- Stockout prediction
- Reorder recommendations
- Supplier-risk scoring
- Lead-time estimation
- Critical-parts prioritization

---

## 3.13 GIS and Location Intelligence

Include map-based visualization for:

- Wells
- Pipelines
- Facilities
- Storage tanks
- Incidents
- Environmental alerts
- Inspection locations
- Work orders
- High-risk zones

Recommended tools:

- Leaflet
- MapLibre
- OpenStreetMap
- PostGIS

All locations must be fictional or generalized for the demo.

---

# 4. AI Agents

Use LangGraph to coordinate specialized agents.

## 4.1 Executive Intelligence Agent

Responsibilities:

- Summarize enterprise performance
- Identify major risks
- Explain production variances
- Generate executive briefings
- Recommend priorities

## 4.2 Production Optimization Agent

Responsibilities:

- Analyze production trends
- Identify bottlenecks
- Compare actual versus target
- Forecast output
- Recommend operational improvements

## 4.3 Predictive Maintenance Agent

Responsibilities:

- Analyze asset condition
- Predict failures
- Recommend maintenance windows
- Prioritize work orders
- Explain contributing factors

## 4.4 Pipeline Integrity Agent

Responsibilities:

- Analyze pipeline risks
- Detect anomalies
- Identify high-risk segments
- Recommend inspections
- Summarize pipeline health

## 4.5 Safety Agent

Responsibilities:

- Classify incidents
- Detect recurring hazards
- Generate safety briefings
- Recommend corrective actions
- Monitor overdue safety items

## 4.6 Environmental Agent

Responsibilities:

- Track environmental indicators
- Identify threshold violations
- Summarize spills and emissions
- Recommend follow-up actions
- Forecast environmental risk

## 4.7 Compliance Agent

Responsibilities:

- Answer policy and regulation questions
- Retrieve supporting evidence
- Identify overdue obligations
- Draft compliance reports
- Flag missing documentation

## 4.8 Incident Response Agent

Responsibilities:

- Summarize incidents
- Suggest severity
- Recommend response actions
- Retrieve similar incidents
- Draft notifications and reports

## 4.9 Supply Chain Agent

Responsibilities:

- Forecast spare-parts demand
- Identify stockout risk
- Recommend purchases
- Analyze supplier performance
- Prioritize critical inventory

## 4.10 Reporting Agent

Responsibilities:

- Generate daily operations reports
- Generate weekly safety reports
- Generate monthly environmental reports
- Generate maintenance summaries
- Generate executive reports

All agents must use structured outputs and must not execute irreversible actions automatically.

---

# 5. Recommended Technology Stack

## Frontend

- Next.js
- React
- TypeScript
- Tailwind CSS
- shadcn/ui
- Recharts or Plotly
- Leaflet or MapLibre
- React Hook Form
- Zod
- TanStack Query

## Backend

- FastAPI
- Python
- Pydantic
- SQLAlchemy
- Alembic
- Celery or background task workers
- WebSocket or Server-Sent Events for alerts

## Data

- PostgreSQL
- PostGIS
- Redis
- ChromaDB or pgvector
- Synthetic time-series data
- Optional TimescaleDB extension

## AI

- OpenAI models
- LangChain
- LangGraph
- Structured output schemas
- Retrieval-augmented generation
- Scikit-learn
- XGBoost
- Pandas
- NumPy

## Infrastructure

- Docker
- Docker Compose
- NGINX
- HTTPS
- GitHub Actions
- AWS, Azure, or GCP
- Object storage for documents and evidence
- Centralized logging and monitoring

---

# 6. High-Level Architecture

```text
Users
  |
Next.js Web Application
  |
Authentication + RBAC
  |
FastAPI API Gateway
  |
  +-- Asset Service
  +-- Production Service
  +-- Maintenance Service
  +-- Pipeline Service
  +-- HSE Service
  +-- Incident Service
  +-- Environmental Service
  +-- Compliance Service
  +-- Supply Chain Service
  +-- Reporting Service
  +-- Notification Service
  |
PostgreSQL + PostGIS
Redis
Object Storage
Vector Database
  |
AI Orchestration Layer
  |
LangGraph Agents
  |
LLM + Predictive Models + RAG
  |
Dashboards, Alerts, Reports, Recommendations
```

Start as a modular monolith. Do not prematurely create microservices. Organize modules so they can be extracted later if scale requires it.

---

# 7. Repository Structure

```text
oilguardian-ai/
├── CLAUDE.md
├── README.md
├── docker-compose.yml
├── .env.example
├── docs/
│   ├── architecture.md
│   ├── data-model.md
│   ├── api-design.md
│   ├── ai-governance.md
│   ├── security.md
│   └── roadmap.md
├── frontend/
│   ├── app/
│   ├── components/
│   ├── features/
│   ├── hooks/
│   ├── lib/
│   ├── services/
│   ├── types/
│   └── tests/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── repositories/
│   │   ├── agents/
│   │   ├── rag/
│   │   ├── ml/
│   │   ├── tasks/
│   │   ├── security/
│   │   └── main.py
│   ├── alembic/
│   ├── tests/
│   └── requirements.txt
├── data/
│   ├── synthetic/
│   ├── seed/
│   └── documents/
├── infrastructure/
│   ├── nginx/
│   ├── docker/
│   ├── terraform/
│   └── monitoring/
└── scripts/
    ├── seed_database.py
    ├── generate_sensor_data.py
    └── ingest_documents.py
```

---

# 8. Core Data Entities

Create schemas and relationships for:

- User
- Role
- Permission
- Organization
- BusinessUnit
- Facility
- Field
- Well
- Pipeline
- PipelineSegment
- Asset
- Sensor
- SensorReading
- ProductionRecord
- ProductionTarget
- DowntimeEvent
- MaintenancePlan
- WorkOrder
- Inspection
- Incident
- CorrectiveAction
- SafetyObservation
- EnvironmentalRecord
- EmissionRecord
- SpillRecord
- ComplianceObligation
- Audit
- AuditFinding
- Document
- DocumentChunk
- AIConversation
- AIResponse
- AIRecommendation
- Supplier
- InventoryItem
- PurchaseOrder
- Shipment
- Notification
- Report
- Risk
- Control
- Evidence
- ActivityLog

Use UUIDs for primary keys.

Include:

- created_at
- updated_at
- created_by
- updated_by
- organization_id
- soft-delete support where appropriate

---

# 9. API Design Principles

Use REST APIs with versioning:

```text
/api/v1/
```

Examples:

```text
/api/v1/auth
/api/v1/users
/api/v1/assets
/api/v1/facilities
/api/v1/wells
/api/v1/pipelines
/api/v1/production
/api/v1/maintenance
/api/v1/work-orders
/api/v1/incidents
/api/v1/safety
/api/v1/environment
/api/v1/compliance
/api/v1/documents
/api/v1/ai
/api/v1/reports
/api/v1/inventory
/api/v1/suppliers
/api/v1/notifications
```

Requirements:

- Pydantic validation
- Pagination
- Filtering
- Sorting
- Search
- Consistent error responses
- OpenAPI documentation
- Request IDs
- Audit logging
- Permission checks
- Rate limiting
- Idempotency where needed

---

# 10. Security Requirements

Security is mandatory.

Implement:

- OAuth2
- JWT access and refresh tokens
- Password hashing
- Role-based access control
- Principle of least privilege
- Organization-level data isolation
- Secure session handling
- API rate limiting
- Input validation
- Output encoding
- CSRF protection where applicable
- CORS restrictions
- Security headers
- HTTPS
- Secret management
- Audit trails
- File-type validation
- Malware scanning hooks
- Data encryption in transit
- Encryption at rest where supported
- Dependency vulnerability scanning
- Container scanning

Never:

- Hardcode secrets
- Commit real credentials
- Log tokens or passwords
- Expose internal stack traces
- Trust user-provided filenames
- Allow unrestricted file uploads
- Allow AI agents to bypass authorization
- Send confidential data to an LLM without explicit controls

---

# 11. AI Governance

Every AI-generated result must include:

- Generated timestamp
- Model identifier
- Confidence or uncertainty statement where appropriate
- Source references for RAG responses
- Human-review status
- User who accepted or rejected the recommendation
- Audit record

AI must not:

- Automatically shut down equipment
- Change production settings
- Issue permits
- Close incidents
- Approve work orders
- Certify compliance
- Replace engineers, operators, regulators, or safety professionals
- Present invented operational values as facts

Use explicit labels:

- AI-generated
- Draft
- Requires human review
- Low confidence
- Insufficient evidence

---

# 12. Synthetic Data Requirements

Generate realistic but fictional data for:

- 5 organizations
- 10 oil and gas fields
- 25 facilities
- 100 wells
- 200 pipeline segments
- 500 assets
- 1,000 work orders
- 300 incidents
- 12 months of production records
- 12 months of environmental records
- At least 1 million synthetic sensor readings
- 100 synthetic policies and procedures
- 50 audit findings
- 5,000 inventory transactions

Synthetic data should include normal and anomalous patterns to demonstrate AI capabilities.

---

# 13. Dashboard Requirements

Create responsive dashboards for:

## Executive Dashboard

- Production
- Cost
- Risk
- Safety
- Environment
- Compliance
- Maintenance
- AI briefing

## Operations Dashboard

- Live production
- Facility status
- Wells
- Downtime
- Alerts
- Bottlenecks

## Maintenance Dashboard

- Asset health
- Predicted failures
- Work order backlog
- Maintenance cost
- Overdue work
- Spare-parts risk

## Pipeline Dashboard

- Segment health
- Pressure anomalies
- Corrosion risk
- Leak alerts
- Inspection status
- GIS map

## HSE Dashboard

- Incident frequency
- Near misses
- Safety observations
- Open corrective actions
- Training compliance
- High-risk locations

## Environmental Dashboard

- Emissions
- Flaring
- Spills
- Water
- Waste
- Permit thresholds
- Environmental alerts

## Compliance Dashboard

- Compliance score
- Open obligations
- Upcoming deadlines
- Audit findings
- Missing evidence
- Remediation progress

---

# 14. Notification and Alerting

Support notifications for:

- Critical equipment risk
- Pipeline anomaly
- Leak indication
- Production drop
- Safety incident
- Environmental threshold breach
- Compliance deadline
- Overdue corrective action
- Low inventory
- Work order escalation
- AI-detected anomaly

Channels may include:

- In-app
- Email
- SMS integration placeholder
- Microsoft Teams integration placeholder
- Slack integration placeholder

Use configurable severity levels:

- Informational
- Low
- Medium
- High
- Critical

---

# 15. Reporting

Generate:

- Daily operations report
- Daily production report
- Weekly maintenance report
- Weekly safety report
- Monthly environmental report
- Monthly compliance report
- Incident investigation report
- Pipeline integrity report
- Asset health report
- Executive performance report
- AI risk summary

Reports should be exportable to:

- PDF
- CSV
- Excel
- JSON

---

# 16. Development Standards

## Backend

- Use type hints.
- Keep route handlers thin.
- Put business logic in services.
- Use repository abstractions for database access.
- Use Pydantic models for validation.
- Use Alembic for migrations.
- Use dependency injection.
- Add docstrings for complex logic.
- Use structured logging.
- Add unit and integration tests.

## Frontend

- Use TypeScript strict mode.
- Use reusable components.
- Separate presentation and data-fetching logic.
- Use accessible labels and keyboard navigation.
- Handle loading, empty, success, and error states.
- Avoid duplicated API logic.
- Validate forms with Zod.
- Use responsive layouts.
- Use consistent design tokens.

## General

- Prefer clear code over clever code.
- Avoid files larger than necessary.
- Do not duplicate business rules.
- Keep functions focused.
- Add comments only when intent is not obvious.
- Preserve backward compatibility where practical.
- Update documentation with architectural changes.

---

# 17. Testing Requirements

Implement:

- Unit tests
- API integration tests
- Database tests
- Authentication tests
- Authorization tests
- RAG evaluation tests
- AI structured-output tests
- Frontend component tests
- End-to-end tests
- Security tests
- Load-test scripts for critical APIs

Critical workflows requiring tests:

- Login
- RBAC
- Asset creation
- Work order lifecycle
- Incident lifecycle
- Document ingestion
- RAG question answering
- AI recommendation review
- Production record ingestion
- Sensor anomaly alert
- Audit logging

---

# 18. Performance and Scalability

Design for:

- Large sensor datasets
- High-volume time-series ingestion
- Dashboard aggregation
- Document retrieval
- Concurrent AI requests
- Background report generation

Use:

- Database indexes
- Partitioning where appropriate
- Redis caching
- Async processing
- Background jobs
- Pagination
- Batch ingestion
- Connection pooling
- Query optimization

Do not load millions of sensor records directly into dashboard pages.

---

# 19. Observability

Implement:

- Structured application logs
- API latency metrics
- Error rates
- Background job status
- AI request latency
- Token usage
- Retrieval quality metrics
- Database performance metrics
- Health checks
- Readiness checks
- Alerting hooks

Recommended:

- OpenTelemetry
- Prometheus
- Grafana
- Sentry

---

# 20. Build Phases

## Phase 1 — Foundation

Build:

- Repository structure
- Docker Compose
- PostgreSQL
- Redis
- FastAPI
- Next.js
- Authentication
- RBAC
- Organization setup
- Base UI layout
- Audit logging

## Phase 2 — Asset and Facility Management

Build:

- Organizations
- Facilities
- Fields
- Wells
- Assets
- Asset details
- Asset status
- Asset health
- GIS locations

## Phase 3 — Production Operations

Build:

- Production records
- Production targets
- Downtime
- Trends
- Production dashboard
- Basic forecasting

## Phase 4 — Maintenance

Build:

- Maintenance plans
- Work orders
- Inspections
- Asset maintenance history
- Predictive maintenance model
- Maintenance dashboard

## Phase 5 — Pipeline Integrity

Build:

- Pipelines
- Segments
- Sensor data
- Integrity inspections
- Anomaly detection
- Pipeline risk scoring
- GIS dashboard

## Phase 6 — HSE and Incident Management

Build:

- Safety observations
- Incidents
- Corrective actions
- Root-cause workflows
- HSE dashboard
- AI incident summarization

## Phase 7 — Environmental and Compliance

Build:

- Emissions
- Spills
- Waste
- Compliance obligations
- Audits
- Findings
- Environmental and compliance dashboards

## Phase 8 — RAG and AI Agents

Build:

- Document ingestion
- Vector search
- RAG assistant
- Source citations
- LangGraph orchestration
- Specialized agents
- Human-review workflow

## Phase 9 — Supply Chain

Build:

- Inventory
- Warehouses
- Suppliers
- Purchase orders
- Demand forecasting
- Stockout predictions

## Phase 10 — Executive Intelligence

Build:

- Executive dashboard
- Executive copilot
- Cross-module risk analysis
- Automated reports
- KPI summaries
- AI-generated briefings

## Phase 11 — Production Readiness

Complete:

- Security hardening
- Load testing
- Observability
- CI/CD
- Backups
- Deployment documentation
- Disaster recovery documentation
- User documentation
- Demo scenarios

---

# 21. Initial Demo Scenarios

The completed demo must support these scenarios:

## Scenario 1: Predicted Pump Failure

1. A pump shows abnormal vibration and temperature.
2. The predictive model raises the failure probability.
3. The Maintenance Agent explains the risk.
4. The system recommends a maintenance window.
5. A user creates a work order.
6. The action appears in the executive risk dashboard.

## Scenario 2: Pipeline Pressure Anomaly

1. Sensor readings indicate an abnormal pressure drop.
2. The system generates a high-severity alert.
3. The Pipeline Agent identifies the affected segment.
4. The GIS map highlights the location.
5. The system recommends inspection and isolation review.
6. A human operator confirms the response.

## Scenario 3: Safety Incident

1. A field supervisor submits an incident report.
2. The AI classifies the incident.
3. The system suggests severity and corrective actions.
4. Similar incidents are retrieved.
5. The HSE manager reviews and approves the actions.
6. The executive dashboard reflects the risk.

## Scenario 4: Compliance Question

A compliance officer asks:

> What inspection requirements apply to this pipeline segment?

The RAG assistant must:

- Retrieve approved documents
- Cite the sources
- Present the relevant sections
- State uncertainty
- Avoid inventing regulatory requirements

## Scenario 5: Production Loss Analysis

An executive asks:

> Why did Field Alpha miss its monthly production target?

The system should analyze:

- Downtime
- Equipment failures
- Well performance
- Maintenance delays
- Operational constraints

Then generate a concise, evidence-based explanation.

---

# 22. Environment Variables

Create `.env.example` with placeholders such as:

```env
APP_ENV=development
APP_NAME=OilGuardian AI
API_V1_PREFIX=/api/v1

DATABASE_URL=postgresql+psycopg://user:password@postgres:5432/oilguardian
REDIS_URL=redis://redis:6379/0

JWT_SECRET_KEY=replace_me
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

OPENAI_API_KEY=
OPENAI_MODEL=
EMBEDDING_MODEL=

VECTOR_DB_PROVIDER=pgvector
OBJECT_STORAGE_PROVIDER=local

NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

Never populate real secrets.

---

# 23. Claude Code Operating Instructions

When modifying this repository:

1. Read this file first.
2. Review existing code before creating new files.
3. Preserve the established architecture.
4. Avoid unnecessary dependencies.
5. Do not rewrite unrelated code.
6. Explain major architectural changes.
7. Add tests for new business logic.
8. Add migrations for schema changes.
9. Update `.env.example` for new configuration.
10. Update documentation for new modules.
11. Use secure defaults.
12. Keep synthetic-data restrictions in place.
13. Never include real oil and gas operational data.
14. Never invent regulatory requirements.
15. Never allow AI output to bypass human approval.
16. Run formatting, linting, and tests before considering a task complete.
17. Report files changed, tests added, and remaining risks.

---

# 24. Definition of Done

A feature is complete only when:

- Functional requirements are implemented.
- Authorization rules are enforced.
- Input validation is present.
- Errors are handled.
- Audit logging is included where required.
- Tests pass.
- UI states are complete.
- Documentation is updated.
- No secrets are committed.
- AI outputs are labeled and reviewable.
- Synthetic-data constraints are respected.
- Accessibility and responsive behavior are checked.

---

# 25. Final Product Vision

OilGuardian AI should look and behave like a modern enterprise operations platform rather than a collection of disconnected AI demos.

The final product should demonstrate:

- Enterprise system design
- AI program architecture
- Secure RAG
- Multi-agent orchestration
- Predictive maintenance
- Time-series analytics
- GIS-based operations
- Industrial risk management
- Human-in-the-loop AI governance
- Cloud-ready deployment
- Executive decision intelligence

The platform must remain explainable, secure, modular, testable, and suitable for demonstration in AI Technical Program Manager, AI Solutions Architect, enterprise architecture, data, cloud, and cybersecurity interviews.
