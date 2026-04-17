/**
 * TypeScript types for React dashboard components
 */

export type EventStatus = 'healthy' | 'warning' | 'error';

export interface DashboardEventSummary {
  event_id: string;
  name: string;
  status: EventStatus;
  contacts_count: number;
  enrichment_coverage: number;
  actions_count: number;
  last_updated: string;
  description?: string;
}

export interface MetricCardData {
  title: string;
  value: string;
  subtitle?: string;
  icon?: string;
}

export interface CoverageBreakdown {
  deep: number;
  light: number;
  total: number;
}

export interface DashboardOverviewResponse {
  total_events: number;
  healthy_events: number;
  warning_events: number;
  error_events: number;
  total_contacts: number;
  total_actions: number;
  average_coverage: number;
  events: DashboardEventSummary[];
  metrics: MetricCardData[];
  coverage_breakdown: CoverageBreakdown;
  last_refresh: string;
}

export interface EventDetailsResponse {
  event_id: string;
  summary: DashboardEventSummary;
  detailed_metrics: Record<string, any>;
  enrichment_data: Record<string, any>;
  action_items: Array<{id: string; description: string; status: string}>;
}
