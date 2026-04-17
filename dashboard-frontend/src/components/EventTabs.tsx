/**
 * Event navigation tabs with status indicators
 * Allows switching between different events in the dashboard
 */

import React from 'react';
import StatusDot from './StatusDot';
import type { DashboardEventSummary } from '../types/dashboard';

interface EventTabsProps {
  events: DashboardEventSummary[];
  activeEventId: string;
  onSelectEvent: (eventId: string) => void;
}

const EventTabs: React.FC<EventTabsProps> = ({ 
  events,
  activeEventId,
  onSelectEvent
}) => {
  // Sort events by status (healthy first, then warning, then error)
  const sortedEvents = [...events].sort((a, b) => {
    const statusOrder = { healthy: 0, warning: 1, error: 2 };
    return statusOrder[a.status] - statusOrder[b.status];
  });

  return (
    <div className="mb-6">
      <div className="flex flex-wrap gap-2 border-b border-gray-200">
        {sortedEvents.map((event) => (
          <button
            key={event.event_id}
            onClick={() => onSelectEvent(event.event_id)}
            className={`px-4 py-2 text-sm font-medium rounded-t-lg transition-colors ${
              activeEventId === event.event_id
                ? 'bg-blue-50 border-b-2 border-blue-500 text-blue-600'
                : 'text-gray-500 hover:text-gray-700 hover:bg-gray-50'
            }`}
          >
            <span className="inline-flex items-center gap-2">
              {event.name}
              <StatusDot status={event.status} size="small" />
            </span>
          </button>
        ))}
      </div>
    </div>
  );
};

export default EventTabs;
