"""
Dashboard schemas for Sotto platform React dashboard.

Defines data contracts for dashboard API endpoints.
"""

from enum import Enum
from typing import List, Optional
from pydantic import BaseModel


class EventStatus(str, Enum):
    """Status of an event in the dashboard."""
    HEALTHY = "healthy"
    WARNING = "warning"
    ERROR = "error"


class DashboardEventSummary(BaseModel):
    """
    Summary of a single event for dashboard display.
    
    Includes status, metrics, and coverage information.
    """
    event_id: str
    name: str
    status: EventStatus
    contacts_count: int = 0
    enrichment_coverage: float = 0.0  # 0.0 to 1.0
    actions_count: int = 0
    last_updated: str
    description: Optional[str] = None


class MetricCardData(BaseModel):
    """Data for a single metric card on the dashboard."""
    title: str
    value: str
    subtitle: Optional[str] = None
    icon: Optional[str] = None


class CoverageBreakdown(BaseModel):
    """Breakdown of enrichment coverage."""
    deep: float = 0.0  # 0.0 to 1.0
    light: float = 0.0  # 0.0 to 1.0
    total: float = 0.0  # 0.0 to 1.0


class DashboardOverviewResponse(BaseModel):
    """
    Complete response for dashboard overview endpoint.
    
    Contains all data needed to render the main dashboard view.
    """
    total_events: int
    healthy_events: int
    warning_events: int
    error_events: int
    total_contacts: int
    total_actions: int
    average_coverage: float
    events: List[DashboardEventSummary]
    metrics: List[MetricCardData]
    coverage_breakdown: CoverageBreakdown
    last_refresh: str


class EventDetailsResponse(BaseModel):
    """
    Response for specific event details endpoint.
    """
    event_id: str
    summary: DashboardEventSummary
    detailed_metrics: dict
    enrichment_data: dict
    action_items: List[dict]
