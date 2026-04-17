/**
 * Visual coverage breakdown bar
 * Shows enrichment coverage as a horizontal bar with deep/light breakdown
 */

import React from 'react';
import type { CoverageBreakdown } from '../types/dashboard';

interface CoverageBarProps {
  breakdown: CoverageBreakdown;
}

const CoverageBar: React.FC<CoverageBarProps> = ({ breakdown }) => {
  const totalWidth = 100;
  const deepWidth = breakdown.deep * totalWidth;
  const lightWidth = breakdown.light * totalWidth;

  return (
    <div className="mb-6">
      <div className="flex items-center gap-4 mb-2">
        <span className="text-sm font-medium text-gray-700">Enrichment Coverage</span>
        <span className="text-sm font-bold text-gray-900">
          {Math.round(breakdown.total * 100)}%
        </span>
      </div>
      
      <div className="w-full bg-gray-200 rounded-full h-4">
        {/* Deep enrichment section */}
        <div
          className="bg-blue-600 h-4 rounded-full"
          style={{ width: `${deepWidth}%` }}
        />
        {/* Light enrichment section */}
        <div
          className="bg-blue-400 h-4 rounded-full"
          style={{ width: `${lightWidth}%` }}
        />
      </div>
      
      <div className="flex justify-between text-xs text-gray-500 mt-1">
        <span>Deep: {Math.round(breakdown.deep * 100)}%</span>
        <span>Light: {Math.round(breakdown.light * 100)}%</span>
      </div>
    </div>
  );
};

export default CoverageBar;
