/**
 * Status indicator dot component
 * Shows event status with color coding
 */

import React from 'react';
import type { EventStatus } from '../types/dashboard';

interface StatusDotProps {
  status: EventStatus;
  size?: 'small' | 'medium' | 'large';
  showText?: boolean;
}

const StatusDot: React.FC<StatusDotProps> = ({ 
  status = 'healthy',
  size = 'medium',
  showText = false
}) => {
  // Map status to CSS classes
  const statusClasses = {
    healthy: 'bg-green-500 border-green-500 text-green-500',
    warning: 'bg-amber-400 border-amber-400 text-amber-400',
    error: 'bg-red-500 border-red-500 text-red-500',
  };

  const sizeClasses = {
    small: 'w-3 h-3 text-xs',
    medium: 'w-4 h-4 text-sm',
    large: 'w-6 h-6 text-lg',
  };

  const dotElement = (
    <div className={`inline-block rounded-full border-2 ${statusClasses[status]} ${sizeClasses[size]}`}>
      {showText && <span className="ml-2 font-medium">{status.charAt(0).toUpperCase() + status.slice(1)}</span>}
    </div>
  );

  // If showText is true, wrap the dot in a span with text
  if (showText) {
    return (
      <span className="inline-flex items-center gap-1.5">
        {dotElement}
        <span className="font-medium text-gray-700">{status.charAt(0).toUpperCase() + status.slice(1)}</span>
      </span>
    );
  }

  return dotElement;
};

export default StatusDot;
