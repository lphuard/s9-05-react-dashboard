/**
 * Summary metric cards display
 * Shows key metrics in card format
 */

import React from 'react';
import type { MetricCardData } from '../types/dashboard';

interface MetricCardsProps {
  metrics: MetricCardData[];
}

const MetricCards: React.FC<MetricCardsProps> = ({ metrics }) => {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4 mb-8">
      {metrics.map((metric, index) => (
        <div
          key={index}
          className="bg-white p-4 rounded-lg border border-gray-200 shadow-sm hover:shadow-md transition-shadow"
        >
          <div className="flex items-center justify-between">
            <div>
              <div className="text-2xl font-bold text-gray-900">{metric.value}</div>
              <div className="text-sm text-gray-600">{metric.title}</div>
              {metric.subtitle && (
                <div className="text-xs text-gray-500 mt-1">{metric.subtitle}</div>
              )}
            </div>
            {metric.icon && (
              <div className="text-3xl">{metric.icon}</div>
            )}
          </div>
        </div>
      ))}
    </div>
  );
};

export default MetricCards;
