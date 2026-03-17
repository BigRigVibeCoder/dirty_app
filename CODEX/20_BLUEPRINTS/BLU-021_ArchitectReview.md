# CODEX Governance Evolution: Sprint 1 Foundation - Architectural Design Document

## 1. SYSTEM DECOMPOSITION

### 1.1 Core Modules

**A. Governance Document System (GOV)**
- **GOV-007**: Agent Permissions Schema (YAML)
- **GOV-008**: Security Baseline Standard
- **GOV-009**: Data Governance Standard
- **GOV-010**: Change Management Protocol
- **GOV-011**: Prompt Governance Standard

**B. Taxonomy & Manifest System**
- `TAG_TAXONOMY.yaml`: Controlled vocabulary for governance tags
- `MANIFEST.yaml`: Machine-readable index of all governance artifacts
- `README.md` files for each CODEX area

**C. Compliance Verification System**
- Manual audit checklist
- README update procedures
- Cross-reference validation

### 1.2 Component Boundaries

```
┌─────────────────────────────────────────────────────────────┐
│                    CODEX TEMPLATE PROJECT                    │
├─────────────────────────────────────────────────────────────┤
│  GOVERNANCE DOCS (GOV-001..011)                             │
│  ├── Identity & Permissions (GOV-007)                       │
│  ├── Security Baseline (GOV-008)                            │
│  ├── Data Governance (GOV-009)                              │
│  ├── Change Management (GOV-010)                            │
│  └── Prompt Governance (GOV-011)                            │
│                                                             │
│  TAXONOMY SYSTEM                                            │
│  ├── TAG_TAXONOMY.yaml                                      │
│  └── Tag validation rules                                   │
│                                                             │
│  MANIFEST SYSTEM                                            │
│  ├── MANIFEST.yaml                                          │
│  └── Cross-reference validation                             │
│                                                             │
│  COMPLIANCE VERIFICATION                                    │
│  ├── Audit checklist                                        │
│  └── README updates                                         │
└─────────────────────────────────────────────────────────────┘
```

### 1.3 Dependency Graph Between GOV Documents

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    GOV DOCUMENT DEPENDENCY GRAPH              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                     │
│   GOV-007 (Permissions) ──────┬──────────────────────────────┐     │
│          │                     │                              │     │
│          ├─────────────────────┼──────────────────────────┐   │     │
│          │                     │                          │   │     │
│          ▼                     ▼                          ▼   ▼     │
│   GOV-008 (Security)    GOV-010 (Change)           GOV-011 (Prompt)  │
│          │                                                  │     │
│          └──────────────────────────┐                       │     │
│                                     │                       │     │
│                                     ▼                       │     │
│                              GOV-009 (Data) ─────────────────┘     │
│                                                                     │
│   DEPENDENCY RULES:                                                │
│   1. GOV-007 is READ-ONLY after Sprint 1 approval                 │
│   2. Changes to GOV-007 require GOV-010 approval workflow          │
│   3. GOV-008, GOV-009, GOV-010, GOV-011 can be updated freely      │
│   4. Forward references allowed; backward references require         │
│      explicit compatibility review                               │
│                                                                     │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. INTERFACE CONTRACTS

### 2.1 Agent Permissions Schema (GOV-007)

```yaml
# File: GOV-007_agent_permissions_schema.yaml
schema_version: "1.0.0"
last_updated: "2026-03-17"
governance_level: "FOUNDATION"

# =============================================================================
# INTERFACE SPECIFICATION - AGENT PERMISSIONS SCHEMA
# =============================================================================
# This schema defines the contract for agent permissions. All implementations
# MUST adhere to the concrete types, return values, and error codes defined here.
# =============================================================================

agent_permissions:
  identity:
    agent_id: 
      type: string
      format: "uuid-v4"  # RFC 4122 compliant UUID
      pattern: "^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$"
      description: "Unique identifier for the agent instance"
      examples: ["550e8400-e29b-41d4-a716-446655440000"]
    
    agent_name: 
      type: string
      pattern: "^[a-zA-Z][a-zA-Z0-9_-]{0,63}$"
      description: "Human-readable name for the agent"
    
    agent_version: 
      type: string
      format: "semver"  # Semantic versioning
      pattern: "^[0-9]+\.[0-9]+\.[0-9]+(-[a-zA-Z0-9]+)?$"
      description: "Version of the agent software"
    
    owner: 
      type: string
      pattern: "^[a-zA-Z0-9_-]{1,63}$"
      description: "Team or individual responsible for this agent"
  
  capabilities:
    - capability_id: 
        type: string
        pattern: "^CAP-[A-Z0-9]{4,6}$"
        description: "Unique identifier for this capability"
      
      name: 
        type: string
        pattern: "^[a-z][a-z0-9_]{0,47}$"
        description: "Name of the capability (lowercase with underscores)"
      
      description: 
        type: string
        max_length: 500
        description: "Human-readable description of what this capability does"
      
      risk_level: 
        type: string
        enum: ["low", "medium", "high", "critical"]
        description: "Risk assessment for this capability"
        # Risk level definitions:
        # - low: Read-only operations, no data modification
        # - medium: Local data modification, no external system impact
        # - high: External system modification, requires approval
        # - critical: System-level access, requires multi-party approval
      
      requires_approval: 
        type: boolean
        default: false
        description: "Whether this capability requires explicit approval before execution"
        # APPROVAL WORKFLOW SPECIFICATION:
        # - If true, the agent MUST request approval from an "approver" role before
        #   executing this capability
        # - Approval request MUST include: agent_id, capability_id, target_resource,
        #   expected_outcome, risk_assessment
        # - Approval response MUST be: APPROVED, REJECTED, or CONDITIONAL
        # - CONDITIONAL requires additional constraints to be met
        # - Approval timeout: 24 hours default; after timeout, request is DENIED
  
  access_control:
    rbac_roles:
      - role: 
          type: string
          enum: ["reader", "writer", "approver", "admin"]
          description: "Predefined role identifier"
        
        permissions: 
          type: array
          items:
            type: string
            pattern: "^(read|write|create|delete|approve|admin):[a-z_]+$"
          description: "List of permissions granted to this role"
          # PERMISSION GRANT RULES:
          # - reader: read:docs, read:code, read:manifest, read:taxonomy
          # - writer: reader permissions + write:code, create:pr, write:docs
          # - approver: writer permissions + approve:changes, read:audit
          # - admin: approver permissions + admin:roles, admin:agents
    
    role_hierarchy:
      description: "Defines how roles interact with each other"
      hierarchy:
        - level: 1
          role: "reader"
          inherits_from: []
        - level: 2
          role: "writer"
          inherits_from: ["reader"]
        - level: 3
          role: "approver"
          inherits_from: ["writer"]
        - level: 4
          role: "admin"
          inherits_from: ["approver"]

# =============================================================================
# INTERFACE CONTRACT - PERMISSION CHECK API
# =============================================================================
# All agent permission checks MUST use this contract.

check_permission:
  input:
    agent_id:
      type: string
      format: uuid-v4
      required: true
    resource:
      type: string
      pattern: "^[a-z_]+:[a-z0-9_-]+$"
      required: true
    action:
      type: string
      enum: ["read", "write", "create", "delete", "approve", "admin"]
      required: true
  
  output:
    allowed:
      type: boolean
      description: "Whether the action is permitted"
    reason:
      type: string
      description: "Human-readable explanation if denied"
  
  error_codes:
    - code: "E001"
      name: "AGENT_NOT_FOUND"
      description: "Agent ID does not exist in the registry"
      http_status: 404
    - code: "E002"
      name: "INVALID_PERMISSION_FORMAT"
      description: "Resource or action format is invalid"
      http_status: 400
    - code: "E003"
      name: "INSUFFICIENT_ROLE"
      description: "Agent role does not have required permission"
      http_status: 403
    - code: "E004"
      name: "APPROVAL_REQUIRED"
      description: "Capability requires prior approval"
      http_status: 403
```

---

### 2.2 Security Baseline Standard (GOV-008)

```yaml
# File: GOV-008_security_baseline.yaml
schema_version: "1.0.0"
last_updated: "2026-03-17"
governance_level: "FOUNDATION"

# =============================================================================
# INTERFACE SPECIFICATION - SECURITY BASELINE STANDARD
# =============================================================================
# This schema defines security requirements for all CODEX components.
# All implementations MUST adhere to these concrete types and requirements.
# =============================================================================

security_baseline:
  vulnerability_management:
    scanning:
      required: true
      frequency: "weekly"
      tools:
        - name: 
            type: string
            enum: ["trivy", "semgrep", "bandit", "OWASP-ZAP"]
            description: "Approved security scanning tools"
      severity_thresholds:
        critical:
          must_fix_within_days: 1
        high:
          must_fix_within_days: 7
        medium:
          must_fix_within_days: 30
        low:
          must_fix_within_days: 90
    
    reporting:
      output_format: "JSON"
      required_fields: ["vulnerability_id", "severity", "affected_component", "remediation_status"]
      retention_days: 2555  # 7 years

  encryption_standards:
    data_at_rest:
      algorithm: "AES-256-GCM"
      key_rotation_days: 90
      key_management: "AWS-KMS"  # or equivalent
      
    data_in_transit:
      protocol: "TLS 1.3"
      min_version: "TLS 1.2"
      cipher_suites:
        - "TLS_AES_256_GCM_SHA384"
        - "TLS_CHACHA20_POLY1305_SHA256"
    
    secrets:
      storage: "HashiCorp Vault"  # or equivalent
      rotation_days: 30
      audit_logging: true

  access_control:
    authentication:
      mfa_required: true
      session_timeout_minutes: 30
      max_failed_attempts: 3
      lockout_duration_minutes: 15
    
    authorization:
      model: "RBAC"  # Role-Based Access Control
      default_role: "reader"
      privilege_escalation: "forbidden"

  audit_logging:
    events:
      - type: string
        enum: ["authentication", "authorization", "data_access", "configuration_change", "admin_action"]
        description: "Types of events that must be logged"
      
    log_format:
      structure: "JSON"
      required_fields:
        - "timestamp"
        - "event_type"
        - "actor_id"
        - "resource"
        - "action"
        - "outcome"
        - "source_ip"
      
    retention_days: 2555  # 7 years
    integrity: "immutable"

# =============================================================================
# INTERFACE CONTRACT - SECURITY SCAN API
# =============================================================================

run_security_scan:
  input:
    target:
      type: string
      enum: ["code", "dependencies", "container", "infrastructure"]
      required: true
    scan_type:
      type: string
      enum: ["full", "incremental", "targeted"]
      default: "incremental"
  
  output:
    scan_id:
      type: string
      format: uuid-v4
      description: "Unique identifier for this scan"
    findings:
      type: array
      items:
        vulnerability_id: string
        severity: string (enum: critical|high|medium|low)
        affected_component: string
        description: string
        remediation_status: string (enum: open|in_progress|resolved|accepted_risk)
    summary:
      critical_count: integer
      high_count: integer
      medium_count: integer
      low_count: integer
  
  error_codes:
    - code: "SEC001"
      name: "SCAN_TARGET_INVALID"
      description: "Invalid scan target specified"
      http_status: 400
    - code: "SEC002"
      name: "SCAN_TOOL_UNAVAILABLE"
      description: "Required security tool is not available"
      http_status: 503
    - code: "SEC003"
      name: "SCAN_TIMEOUT"
      description: "Scan exceeded maximum execution time"
      http_status: 504
```

---

### 2.3 Data Governance Standard (GOV-009)

```yaml
# File: GOV-009_data_governance.yaml
schema_version: "1.0.0"
last_updated: "2026-03-17"
governance_level: "FOUNDATION"

# =============================================================================
# INTERFACE SPECIFICATION - DATA GOVERNANCE STANDARD
# =============================================================================
# This schema defines data classification, retention, privacy, and quality standards.
# =============================================================================

data_governance:
  classification:
    tiers:
      - tier: "public"
        code: "PUB"
        description: "Information that can be freely shared"
        handling_requirements: ["no_encryption_required", "no_access_control"]
        
      - tier: "internal"
        code: "INT"
        description: "Information for internal use only"
        handling_requirements: ["encryption_at_rest", "authentication_required"]
        
      - tier: "confidential"
        code: "CONF"
        description: "Sensitive business information"
        handling_requirements: ["encryption_at_rest", "encryption_in_transit", "rbac_enforcement", "audit_logging"]
        
      - tier: "restricted"
        code: "REST"
        description: "Highly sensitive personal or regulatory data"
        handling_requirements: ["encryption_at_rest", "encryption_in_transit", "mfa_required", "full_audit_logging", "data_masking"]
    
    classification_required: true
    default_tier: "internal"
    reclassification_triggers:
      - "regulatory_change"
      - "business_context_change"
      - "data_volume_change"

  retention_policies:
    data_categories:
      - category: "transaction_logs"
        retention_days: 2555  # 7 years
        deletion_method: "secure_wipe"
        
      - category: "user_data"
        retention_days: 1825  # 5 years post-account-deletion
        deletion_method: "cryptographic_erasure"
        
      - category: "audit_logs"
        retention_days: 2555  # 7 years
        deletion_method: "immutable_archive"
        
      - category: "temporary_cache"
        retention_days: 1
        deletion_method: "immediate_deletion"
    
    retention_enforcement: "automatic"
    legal_hold_override: true

  privacy_requirements:
    pii_handling:
      detection_required: true
      detection_method: "automated_scanning"
      pii_types:
        - "email"
        - "phone"
        - "ssn"
        - "credit_card"
        - "biometric"
      
    consent_management:
      consent_required: true
      consent_storage: "encrypted_database"
      consent_verification: "double_opt_in"
    
    data_subject_rights:
      right_to_access: true
      right_to_deletion: true
      right_to_portability: true
      response_deadline_days: 30

  data_quality:
    standards:
      - dimension: "accuracy"
        measurement: "error_rate_threshold"
        threshold: 0.01  # 1% maximum error rate
        
      - dimension: "completeness"
        measurement: "null_percentage"
        threshold: 0.05  # 5% maximum nulls
        
      - dimension: "consistency"
        measurement: "validation_rule_pass_rate"
        threshold: 0.99  # 99% pass rate
        
      - dimension: "timeliness"
        measurement: "stale_data_percentage"
        threshold: 0.02  # 2% maximum stale data
    
    quality_monitoring: "continuous"
    quality_reports: "weekly"

# =============================================================================
# INTERFACE CONTRACT - DATA CLASSIFICATION API
# =============================================================================

classify_data:
  input:
    data_id:
      type: string
      format: uuid-v4
      required: true
    data_content:
      type: string
      description: "Content or metadata to classify"
    data_context:
      type: object
      properties:
        source_system: string
        data_owner: string
        intended_use: string
  
  output:
    classification_tier:
      type: string
      enum: ["public", "internal", "confidential", "restricted"]
    confidence_score:
      type: number
      minimum: 0
      maximum: 1
    pii_detected:
      type: boolean
    pii_types:
      type: array
      items:
        type: string
    recommended_handling:
      type: array
      items:
        type: string
  
  error_codes:
    - code: "DATA001"
      name: "DATA_NOT_FOUND"
      description: "Data ID does not exist"
      http_status: 404
    - code: "DATA002"
      name: "CLASSIFICATION_FAILED"
      description: "Automated classification could not determine tier"
      http_status: 500
    - code: "DATA003"
      name: "INVALID_DATA_FORMAT"
      description: "Data format not supported for classification"
      http_status: 400
```

---

### 2.4 Change Management Protocol (GOV-010)

```yaml
# File: GOV-010_change_management.yaml
schema_version: "1.0.0"
last_updated: "2026-03-17"
governance_level: "FOUNDATION"

# =============================================================================
# INTERFACE SPECIFICATION - CHANGE MANAGEMENT PROTOCOL
# =============================================================================
# This schema defines the change request workflow, approval processes, and rollback procedures.
# =============================================================================

change_management:
  change_types:
    - type: "emergency"
      code: "EMERG"
      description: "Critical production fix requiring immediate action"
      approval_required: false  # Post-hoc approval allowed
      sla_hours: 4
      
    - type: "standard"
      code: "STD"
      description: "Normal feature or improvement change"
      approval_required: true
      sla_hours: 168  # 1 week
      
    - type: "major"
      code: "MAJ"
      description: "Significant architectural or breaking change"
      approval_required: true
      multi_party_approval: true
      sla_hours: 720  # 30 days
      
    - type: "routine"
      code: "ROUT"
      description: "Low-risk documentation or configuration update"
      approval_required: false
      sla_hours: 24

  workflow_states:
    states:
      - state: "draft"
        allowed_transitions: ["submitted"]
      - state: "submitted"
        allowed_transitions: ["approved", "rejected", "needs_revision"]
      - state: "needs_revision"
        allowed_transitions: ["submitted"]
      - state: "approved"
        allowed_transitions: ["in_progress", "cancelled"]
      - state: "in_progress"
        allowed_transitions: ["completed", "failed", "rolled_back"]
      - state: "completed"
        allowed_transitions: []
      - state: "failed"
        allowed_transitions: ["rolled_back"]
      - state: "rolled_back"
        allowed_transitions: []
      - state: "rejected"
        allowed_transitions: []
      - state: "cancelled"
        allowed_transitions: []

  approval_requirements:
    by_change_type:
      emergency:
        approvers: ["any_admin"]
        post_approval_required: true
        post_approval_deadline_hours: 24
        
      standard:
        approvers: ["tech_lead", "product_owner"]
        min_approvals: 1
        
      major:
        approvers: ["tech_lead", "product_owner", "security_lead"]
        min_approvals: 2
        
      routine:
        approvers: []
        approval_required: false

  rollback_procedures:
    automatic_rollback_triggers:
      - "deployment_failure"
      - "health_check_failure"
      - "error_rate_exceeds_threshold"
      
    rollback_timeout_minutes: 30
    rollback_verification_required: true

# =============================================================================
# INTERFACE CONTRACT - CHANGE REQUEST API
# =============================================================================

create_change_request:
  input:
    title:
      type: string
      min_length: 5
      max_length: 200
      required: true
    description:
      type: string
      min_length: 20
      max_length: 5000
      required: true
    change_type:
      type: string
      enum: ["emergency", "standard", "major", "routine"]
      required: true
    affected_components:
      type: array
      items:
        type: string
      min_items: 1
    risk_assessment:
      type: object
      properties:
        risk_level: string (enum: low|medium|high|critical)
        impact_description: string
        mitigation_plan: string
    rollback_plan:
      type: string
      max_length: 2000
  
  output:
    change_id:
      type: string
      format: uuid-v4
    status:
      type: string
      enum: ["draft", "submitted"]
    created_at:
      type: string
      format: date-time
    approval_deadline:
      type: string
      format: date-time
  
  error_codes:
    - code: "CHG001"
      name: "INVALID_CHANGE_TYPE"
      description: "Change type is not recognized"
      http_status: 400
    - code: "CHG002"
      name: "MISSING_REQUIRED_FIELDS"
      description: "Required fields are missing"
      http_status: 400
    - code: "CHG003"
      name: "RISK_ASSESSMENT_REQUIRED"
      description: "Risk assessment mandatory for this change type"
      http_status: 400

approve_change:
  input:
    change_id:
      type: string
      format: uuid-v4
      required: true
    approver_id:
      type: string
      format: uuid-v4
      required: true
    decision:
      type: string
      enum: ["approved", "rejected", "conditional"]
      required: true
    comments:
      type: string
      max_length: 1000
    conditions:
      type: array
      items:
        type: string
      description: "Required conditions for conditional approval"
  
  output:
    change_id: string
    new_status: string
    approved_by: string
    approved_at: string
    conditions: array (if conditional)
  
  error_codes:
    - code: "CHG101"
      name: "CHANGE_NOT_FOUND"
      description: "Change ID does not exist"
      http_status: 404
    - code: "CHG102"
      name: "INVALID_STATE_TRANSITION"
      description: "Cannot approve in current state"
      http_status: 409
    - code: "CHG103"
      name: "NOT_AUTHORIZED"
      description: "Approver does not have permission"
      http_status: 403
```

---

### 2.5 Prompt Governance Standard (GOV-011)

```yaml
# File: GOV-011_prompt_governance.yaml
schema_version: "1.0.0"
last_updated: "2026-03-17"
governance_level: "FOUNDATION"

# =============================================================================
# INTERFACE SPECIFICATION - PROMPT GOVERNANCE STANDARD
# =============================================================================
# This schema defines prompt templates, version control, and review processes.
# =============================================================================

prompt_governance:
  prompt_registry:
    required: true
    storage_format: "YAML"
    registry_location: "prompts/registry.yaml"
    
  version_control:
    versioning_scheme: "semver"
    major_version_bump_triggers:
      - "model_architecture_change"
      - "output_format_change"
      - "behavioral_change"
    minor_version_bump_triggers:
      - "parameter_adjustment"
      - "new_capability"
    patch_version_bump_triggers:
      - "typo_fix"
      - "clarification"
      
  prompt_structure:
    required_sections:
      - section: "meta"
        fields:
          - prompt_id
          - version
          - author
          - created_date
          - last_modified
          - status
          
      - section: "configuration"
        fields:
          - model
          - temperature
          - max_tokens
          - top_p
          
      - section: "system_prompt"
        fields:
          - content
          - max_length
          
      - section: "user_template"
        fields:
          - template
          - variables
          
      - section: "examples"
        fields:
          - input
          - expected_output
          
      - section: "constraints"
        fields:
          - forbidden_topics
          - required_behaviors
          - output_format_rules

  review_process:
    review_required_for:
      - "new_prompt"
      - "major_version_change"
      - "status_change_to_production"
      
    review_levels:
      - level: 1
        reviewer: "peer"
        required: true
        
      - level: 2
        reviewer: "tech_lead"
        required_for: ["major", "critical"]
        
      - level: 3
        reviewer: "security_review"
        required_for: ["critical"]

  testing_requirements:
    test_cases_required: true
    min_test_cases: 3
    test_coverage_metrics:
      - "edge_cases"
      - "boundary_conditions"
      - "error_handling"
    acceptance_criteria:
      min_success_rate: 0.95

# =============================================================================
# INTERFACE CONTRACT - PROMPT MANAGEMENT API
# =============================================================================

register_prompt:
  input:
    prompt_id:
      type: string
      pattern: "^PROMPT-[A-Z0-9]{4,8}$"
      required: true
    version:
      type: string
      format: semver
      required: true
    author:
      type: string
      required: true
    configuration:
      type: object
      properties:
        model: string
        temperature: number (min: 0, max: 2)
        max_tokens: integer (min: 1, max: 32000)
        top_p: number (min: 0, max: 1)
    system_prompt:
      type: string
      max_length: 8000
    user_template:
      type: string
      max_length: 4000
    examples:
      type: array
      items:
        input: string
        expected_output: string
    constraints:
      type: object
      properties:
        forbidden_topics: array
        required_behaviors: array
        output_format_rules: string
  
  output:
    prompt_id: string
    version: string
    status: string (enum: draft|review|approved|production|deprecated)
    registered_at: string (format: date-time)
  
  error_codes:
    - code: "PROMPT001"
      name: "PROMPT_ID_CONFLICT"
      description: "Prompt ID already exists"
      http_status: 409
    - code: "PROMPT002"
      name: "INVALID_VERSION_FORMAT"
      description: "Version does not follow semver"
      http_status: 400
    - code: "PROMPT003"
      name: "MISSING_REQUIRED_SECTION"
      description: "Required prompt section is missing"
      http_status: 400
    - code: "PROMPT004"
      name: "CONFIGURATION_INVALID"
      description: "Prompt configuration values out of range"
      http_status: 400

update_prompt_status:
  input:
    prompt_id:
      type: string
      format: uuid-v4
      required: true
    new_status:
      type: string
      enum: ["draft", "review", "approved", "production", "deprecated"]
      required: true
    reviewer_id:
      type: string
      format: uuid-v4
      required: true
    review_comments:
      type: string
      max_length: 2000
  
  output:
    prompt_id: string
    previous_status: string
    new_status: string
    updated_at: string (format: date-time)
    reviewed_by: string
  
  error_codes:
    - code: "PROMPT101"
      name: "PROMPT_NOT_FOUND"
      description: "Prompt ID does not exist"
      http_status: 404
    - code: "PROMPT102"
      name: "INVALID_STATUS_TRANSITION"
      description: "Cannot transition to requested status"
      http_status: 409
    - code: "PROMPT103"
      name: "REVIEW_REQUIRED"
      description: "Review must be completed before status change"
      http_status: 403
```

---

### 2.6 Tag Taxonomy Schema (TAG_TAXONOMY.yaml)

```yaml
# File: TAG_TAXONOMY.yaml
schema_version: "1.0.0"
last_updated: "2026-03-17"
governance_level: "FOUNDATION"

# =============================================================================
# INTERFACE SPECIFICATION - TAG TAXONOMY
# =============================================================================
# This schema defines the controlled vocabulary for governance tags.
# All tags used in CODEX MUST be defined here.
# =============================================================================

taxonomy:
  version: "1.0.0"
  namespace: "codex"
  
  tag_categories:
    - category: "governance"
      description: "Tags related to governance documents and policies"
      tags:
        - tag: "gov:foundation"
          description: "Core governance document for Sprint 1"
          applies_to: ["GOV-007", "GOV-008", "GOV-009", "GOV-010", "GOV-011"]
          
        - tag: "gov:security"
          description: "Security-related governance"
          applies_to: ["GOV-008"]
          
        - tag: "gov:data"
          description: "Data governance-related"
          applies_to: ["GOV-009"]
          
        - tag: "gov:change"
          description: "Change management-related"
          applies_to: ["GOV-010"]
          
        - tag: "gov:prompt"
          description: "Prompt governance-related"
          applies_to: ["GOV-011"]

    - category: "component"
      description: "Tags identifying component types"
      tags:
        - tag: "comp:schema"
          description: "Schema or interface definition"
          applies_to: ["GOV-007", "TAG_TAXONOMY", "MANIFEST"]
          
        - tag: "comp:standard"
          description: "Standard or baseline document"
          applies_to: ["GOV-008", "GOV-009"]
          
        - tag: "comp:protocol"
          description: "Protocol or workflow definition"
          applies_to: ["GOV-010", "GOV-011"]

    - category: "status"
      description: "Tags indicating document status"
      tags:
        - tag: "status:active"
          description: "Currently in effect"
          
        - tag: "status:draft"
          description: "Under development"
          
        - tag: "status:deprecated"
          description: "Superseded or obsolete"

    - category: "compliance"
      description: "Tags for compliance requirements"
      tags:
        - tag: "compliance:required"
          description: "Mandatory compliance item"
          
        - tag: "compliance:audit"
          description: "Subject to audit"

  tag_validation:
    naming_convention:
      pattern: "^[a-z]+:[a-z0-9_]+$"
      max_length: 50
    required_tags_per_document:
      minimum: 2
      required:
        - "governance:*"
        - "status:*"

# =============================================================================
# INTERFACE CONTRACT - TAG VALIDATION API
# =============================================================================

validate_tags:
  input:
    document_id:
      type: string
      required: true
    tags:
      type: array
      items:
        type: string
      required: true
      min_items: 1
  
  output:
    valid:
      type: boolean
    validated_tags:
      type: array
      items:
        tag: string
        valid: boolean
        reason: string (if invalid)
    missing_required:
      type: array
      items: string
  
  error_codes:
    - code: "TAG001"
      name: "INVALID_TAG_FORMAT"
      description: "Tag does not match naming convention"
      http_status: 400
    - code: "TAG002"
      name: "UNKNOWN_TAG"
      description: "Tag is not defined in taxonomy"
      http_status: 400
    - code: "TAG003"
      name: "INSUFFICIENT_TAGS"
      description: "Document does not have minimum required tags"
      http_status: 400
```

---

### 2.7 Manifest Schema (MANIFEST.yaml)

```yaml
# File: MANIFEST.yaml
schema_version: "1.0.0"
last_updated: "2026-03-17"
governance_level: "FOUNDATION"

# =============================================================================
# INTERFACE SPECIFICATION - MANIFEST
# =============================================================================
# This schema defines the machine-readable index of all governance artifacts.
# =============================================================================

manifest:
  metadata:
    manifest_id:
      type: string
      format: uuid-v4
    created:
      type: string
      format: date-time
    last_updated:
      type: string
      format: date-time
    version: string
    total_artifacts: integer
  
  artifacts:
    - artifact_id:
        type: string
        pattern: "^GOV-[0-9]{3}$|^TAG_TAXONOMY$|^MANIFEST$"
        description: "Unique identifier for this artifact"
        
      name:
        type: string
        description: "Human-readable name"
        
      type:
        type: string
        enum: ["governance_document", "taxonomy", "manifest", "template"]
        
      file_path:
        type: string
        description: "Relative path to the artifact file"
        
      version:
        type: string
        format: semver
        
      status:
        type: string
        enum: ["active", "draft", "deprecated"]
        
      tags:
        type: array
        items:
