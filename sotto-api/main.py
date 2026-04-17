"""
Modified main.py to include dashboard API endpoints.

Adds dashboard routes to the existing FastAPI application.
"""

from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from .src.schemas.dashboard_schemas import (
    DashboardOverviewResponse,
    EventDetailsResponse,
    DashboardEventSummary,
    EventStatus,
    MetricCardData,
    CoverageBreakdown,
)
from datetime import datetime
from typing import List


app = FastAPI(title="Sotto API with Dashboard")

# Add CORS middleware if not already present
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Mock data for dashboard
MOCK_EVENTS = [
    DashboardEventSummary(
        event_id="evt-001",
        name="Event Alpha",
        status=EventStatus.HEALTHY,
        contacts_count=1250,
        enrichment_coverage=0.85,
        actions_count=42,
        last_updated="2026-04-17T19:00:00Z",
        description="High priority event with good coverage"
    ),
    DashboardEventSummary(
        event_id="evt-002",
        name="Event Beta",
        status=EventStatus.WARNING,
        contacts_count=890,
        enrichment_coverage=0.65,
        actions_count=15,
        last_updated="2026-04-17T18:30:00Z",
        description="Medium priority with partial coverage"
    ),
    DashboardEventSummary(
        event_id="evt-003",
        name="Event Gamma",
        status=EventStatus.ERROR,
        contacts_count=2100,
        enrichment_coverage=0.45,
        actions_count=8,
        last_updated="2026-04-17T17:45:00Z",
        description="Low coverage, needs attention"
    ),
]


# Dashboard API Router
router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])


@router.get("/overview", response_model=DashboardOverviewResponse)
async def get_dashboard_overview():
    """
    Get complete dashboard overview with all metrics.
    
    Returns aggregated data for the main dashboard view.
    """
    # Calculate metrics
    healthy_count = sum(1 for e in MOCK_EVENTS if e.status == EventStatus.HEALTHY)
    warning_count = sum(1 for e in MOCK_EVENTS if e.status == EventStatus.WARNING)
    error_count = sum(1 for e in MOCK_EVENTS if e.status == EventStatus.ERROR)
    
    total_contacts = sum(e.contacts_count for e in MOCK_EVENTS)
    total_actions = sum(e.actions_count for e in MOCK_EVENTS)
    avg_coverage = sum(e.enrichment_coverage for e in MOCK_EVENTS) / len(MOCK_EVENTS)
    
    # Create metric cards
    metrics = [
        MetricCardData(
            title="Total Events",
            value=str(len(MOCK_EVENTS)),
            subtitle="Across all categories",
            icon="📊"
        ),
        MetricCardData(
            title="Healthy Events",
            value=str(healthy_count),
            subtitle=f"{healthy_count}/{len(MOCK_EVENTS)} operational",
            icon="🟢"
        ),
        MetricCardData(
            title="Total Contacts",
            value=str(total_contacts),
            subtitle="Enriched individuals",
            icon="👥"
        ),
        MetricCardData(
            title="Total Actions",
            value=str(total_actions),
            subtitle="Pending tasks",
            icon="✅"
        ),
        MetricCardData(
            title="Avg Coverage",
            value=f"{avg_coverage*100:.1f}%",
            subtitle="Enrichment completeness",
            icon="📈"
        ),
    ]
    
    # Create coverage breakdown
    coverage_breakdown = CoverageBreakdown(
        deep=0.55,
        light=0.30,
        total=avg_coverage
    )
    
    return DashboardOverviewResponse(
        total_events=len(MOCK_EVENTS),
        healthy_events=healthy_count,
        warning_events=warning_count,
        error_events=error_count,
        total_contacts=total_contacts,
        total_actions=total_actions,
        average_coverage=avg_coverage,
        events=list(MOCK_EVENTS),
        metrics=metrics,
        coverage_breakdown=coverage_breakdown,
        last_refresh=datetime.utcnow().isoformat()
    )


@router.get("/events/{event_id}", response_model=EventDetailsResponse)
async def get_event_details(event_id: str):
    """
    Get detailed information for a specific event.
    
    Returns comprehensive data about a single event.
    """
    # Find the event
    event = next((e for e in MOCK_EVENTS if e.event_id == event_id), None)
    
    if not event:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Event not found")
    
    # Create detailed response
    return EventDetailsResponse(
        event_id=event.event_id,
        summary=event,
        detailed_metrics={
            "contacts_processed": event.contacts_count,
            "enrichment_rate": f"{event.enrichment_coverage*100:.1f}%",
            "actions_pending": event.actions_count,
            "last_update": event.last_updated
        },
        enrichment_data={
            "deep_enrichment": event.enrichment_coverage * 0.6,
            "light_enrichment": event.enrichment_coverage * 0.4,
            "coverage_trend": "stable"
        },
        action_items=[
            {"id": f"action-{i}", "description": f"Review event {i+1}", "status": "pending"}
            for i in range(event.actions_count)
        ]
    )


# Include the dashboard router
app.include_router(router)


# Health check endpoint
@app.get("/")
async def root():
    return {"message": "Sotto API with Dashboard - Running"}
