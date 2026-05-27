"""
Oracle OIC Integration Patterns Library
=========================================
REST/SOAP integration pattern templates + mock OIC orchestration engine
Author: Tajudeen Jalaudin
Based on 25 years of Oracle OIC, IBM APIC, IBM ESB integration experience
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import uuid
import json
from datetime import datetime

app = FastAPI(title="OIC Integration Patterns Library", version="1.0.0")

# ── Pattern Registry ──────────────────────────────────────────
PATTERNS = {
    "REST_TO_REST": {
        "name": "REST to REST Orchestration",
        "description": "Invoke a REST backend and transform response to caller format.",
        "use_cases": ["Core Banking API", "Mobile Banking Gateway", "Open Banking"],
        "steps": ["Receive REST request", "Map input to backend schema", "Invoke backend REST API", "Map response", "Return to caller"],
    },
    "REST_TO_SOAP": {
        "name": "REST to SOAP Bridging",
        "description": "Accept REST call and proxy to legacy SOAP service.",
        "use_cases": ["Legacy AML system", "FIRCO Trust integration", "Core Banking SOAP"],
        "steps": ["Receive REST", "Transform JSON→XML", "Invoke SOAP service", "Transform XML→JSON", "Return REST response"],
    },
    "SCHEDULED_SYNC": {
        "name": "Scheduled Data Synchronisation",
        "description": "Periodic batch sync from source to target system.",
        "use_cases": ["Biotime HR sync", "GL reconciliation", "FX rate update"],
        "steps": ["Trigger on schedule", "Extract from source", "Transform data", "Load to target", "Send notification"],
    },
    "EVENT_DRIVEN": {
        "name": "Event-Driven Integration",
        "description": "React to business events via Kafka or MQ.",
        "use_cases": ["Payment event", "KYC status change", "Account creation"],
        "steps": ["Consume event from Kafka/MQ", "Enrich payload", "Route to subscriber systems", "Acknowledge event"],
    },
    "SAGA_PATTERN": {
        "name": "Saga / Compensating Transaction",
        "description": "Handle distributed transaction failures with compensating actions.",
        "use_cases": ["Multi-bank transfer", "Loan disbursement", "Trade settlement"],
        "steps": ["Execute step 1", "On failure: compensate step 1", "Execute step 2", "On failure: compensate 1+2", "Final commit"],
    },
}

# In-memory integration run log
INTEGRATION_RUNS = []

# --- Models ---
class IntegrationRequest(BaseModel):
    pattern: str
    source_system: str
    target_system: str
    payload: dict
    correlation_id: Optional[str] = None

class IntegrationRun(BaseModel):
    run_id: str
    pattern: str
    status: str
    steps_completed: List[str]
    duration_ms: int
    timestamp: str

# --- Endpoints ---
@app.get("/api/v1/patterns")
def list_patterns():
    """List all available OIC integration patterns."""
    return {
        "count": len(PATTERNS),
        "patterns": [{"key": k, "name": v["name"], "description": v["description"]} for k, v in PATTERNS.items()]
    }

@app.get("/api/v1/patterns/{pattern_key}")
def get_pattern(pattern_key: str):
    """Get full details of an integration pattern."""
    pattern = PATTERNS.get(pattern_key.upper())
    if not pattern:
        raise HTTPException(status_code=404, detail=f"Pattern '{pattern_key}' not found.")
    return pattern

@app.post("/api/v1/integrations/run")
def run_integration(request: IntegrationRequest):
    """Simulate running an OIC integration flow."""
    pattern = PATTERNS.get(request.pattern.upper())
    if not pattern:
        raise HTTPException(status_code=400, detail=f"Unknown pattern: {request.pattern}")

    run_id = request.correlation_id or str(uuid.uuid4())
    steps_completed = []

    # Simulate step execution
    for step in pattern["steps"]:
        steps_completed.append(f"✓ {step}")

    run = {
        "run_id": run_id,
        "pattern": pattern["name"],
        "source": request.source_system,
        "target": request.target_system,
        "status": "SUCCESS",
        "steps_completed": steps_completed,
        "payload_keys": list(request.payload.keys()),
        "duration_ms": len(pattern["steps"]) * 12,  # Mock timing
        "timestamp": datetime.utcnow().isoformat(),
    }

    INTEGRATION_RUNS.append(run)
    return run

@app.get("/api/v1/integrations/history")
def get_history(limit: int = 20):
    return {"count": len(INTEGRATION_RUNS), "runs": INTEGRATION_RUNS[-limit:]}

@app.get("/health")
def health():
    return {"status": "ok", "patterns_available": len(PATTERNS), "runs_executed": len(INTEGRATION_RUNS)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8005, reload=True)
