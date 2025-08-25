'use client'

import { PBARVector } from '@/lib/api'

interface TriangleChartProps {
  pbar: PBARVector
  size?: number
  showLabels?: boolean
}

export function TriangleChart({ pbar, size = 120, showLabels = false }: TriangleChartProps) {
  // Convert PBAR values to triangle coordinates
  // Using equilateral triangle with vertices at (0.5, 0), (0, 1), (1, 1)
  const triangleSize = size
  const centerX = triangleSize / 2
  const centerY = triangleSize / 2
  const radius = triangleSize * 0.4

  // Calculate point position based on PBAR values
  // P (Practicality) - bottom vertex
  // R (Reproducibility) - top-left vertex  
  // C (Credibility) - top-right vertex
  const pointX = centerX + (pbar.c - pbar.r) * radius * 0.866 // cos(30°)
  const pointY = centerY + (1 - pbar.p - (pbar.r + pbar.c) * 0.5) * radius

  // Triangle vertices
  const vertices = [
    { x: centerX, y: centerY - radius }, // Top (R)
    { x: centerX - radius * 0.866, y: centerY + radius * 0.5 }, // Bottom-left (P)
    { x: centerX + radius * 0.866, y: centerY + radius * 0.5 }, // Bottom-right (C)
  ]

  return (
    <div className="relative">
      <svg
        width={triangleSize}
        height={triangleSize}
        viewBox={`0 0 ${triangleSize} ${triangleSize}`}
        className="mx-auto"
      >
        {/* Background triangle */}
        <polygon
          points={`${vertices[0].x},${vertices[0].y} ${vertices[1].x},${vertices[1].y} ${vertices[2].x},${vertices[2].y}`}
          fill="none"
          stroke="#e5e7eb"
          strokeWidth="2"
        />

        {/* PBAR point */}
        <circle
          cx={pointX}
          cy={pointY}
          r="4"
          fill="#3b82f6"
          stroke="white"
          strokeWidth="2"
        />

        {/* Vertex labels */}
        {showLabels && (
          <>
            <text
              x={vertices[0].x}
              y={vertices[0].y - 10}
              textAnchor="middle"
              className="text-xs font-medium fill-gray-600"
            >
              R
            </text>
            <text
              x={vertices[1].x - 10}
              y={vertices[1].y + 15}
              textAnchor="middle"
              className="text-xs font-medium fill-gray-600"
            >
              P
            </text>
            <text
              x={vertices[2].x + 10}
              y={vertices[2].y + 15}
              textAnchor="middle"
              className="text-xs font-medium fill-gray-600"
            >
              C
            </text>
          </>
        )}

        {/* Grid lines for reference */}
        <g stroke="#f3f4f6" strokeWidth="1" opacity="0.5">
          {/* Horizontal lines */}
          {[0.2, 0.4, 0.6, 0.8].map((level) => (
            <line
              key={`h-${level}`}
              x1={centerX - radius * 0.866 * (1 - level)}
              y1={centerY + radius * 0.5 * (1 - level)}
              x2={centerX + radius * 0.866 * (1 - level)}
              y2={centerY + radius * 0.5 * (1 - level)}
            />
          ))}
          
          {/* Diagonal lines from top to bottom-left */}
          {[0.2, 0.4, 0.6, 0.8].map((level) => (
            <line
              key={`dl-${level}`}
              x1={centerX - radius * 0.866 * level}
              y1={centerY - radius * 0.5 * level}
              x2={centerX}
              y2={centerY - radius}
            />
          ))}
          
          {/* Diagonal lines from top to bottom-right */}
          {[0.2, 0.4, 0.6, 0.8].map((level) => (
            <line
              key={`dr-${level}`}
              x1={centerX + radius * 0.866 * level}
              y1={centerY - radius * 0.5 * level}
              x2={centerX}
              y2={centerY - radius}
            />
          ))}
        </g>
      </svg>
    </div>
  )
}
