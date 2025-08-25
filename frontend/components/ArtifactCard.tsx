'use client'

import { Artifact } from '@/lib/api'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import { TriangleChart } from './TriangleChart'
import { FileText, MessageCircle, CheckCircle, XCircle, ExternalLink } from 'lucide-react'

interface ArtifactCardProps {
  artifact: Artifact
  onViewDetails?: (artifactId: string) => void
  showActions?: boolean
}

export function ArtifactCard({ 
  artifact, 
  onViewDetails, 
  showActions = true 
}: ArtifactCardProps) {
  return (
    <Card className="w-full hover:shadow-lg transition-shadow">
      <CardHeader className="pb-3">
        <div className="flex items-start justify-between">
          <CardTitle className="text-lg font-semibold line-clamp-2">
            {artifact.title}
          </CardTitle>
          {artifact.doi && (
            <Button variant="ghost" size="sm" className="shrink-0">
              <ExternalLink className="h-4 w-4" />
            </Button>
          )}
        </div>
        {artifact.abstract && (
          <p className="text-sm text-muted-foreground line-clamp-3">
            {artifact.abstract}
          </p>
        )}
      </CardHeader>
      
      <CardContent className="space-y-4">
        {/* PBAR Triangle */}
        <div className="space-y-2">
          <div className="flex items-center space-x-2">
            <FileText className="h-4 w-4 text-primary" />
            <span className="text-sm font-medium">PBAR Profile</span>
          </div>
          <div className="flex justify-center">
            <TriangleChart pbar={artifact.pbar_vector} size={100} />
          </div>
          <div className="grid grid-cols-3 gap-2 text-xs text-center">
            <div>
              <div className="font-medium text-blue-600">P: {artifact.pbar_vector.p.toFixed(2)}</div>
              <div className="text-muted-foreground">Practicality</div>
            </div>
            <div>
              <div className="font-medium text-green-600">R: {artifact.pbar_vector.r.toFixed(2)}</div>
              <div className="text-muted-foreground">Reproducibility</div>
            </div>
            <div>
              <div className="font-medium text-purple-600">C: {artifact.pbar_vector.c.toFixed(2)}</div>
              <div className="text-muted-foreground">Credibility</div>
            </div>
          </div>
        </div>

        {/* Tags */}
        {artifact.tags.length > 0 && (
          <div className="flex flex-wrap gap-1">
            {artifact.tags.slice(0, 3).map((tag, index) => (
              <Badge key={index} variant="secondary" className="text-xs">
                {tag}
              </Badge>
            ))}
            {artifact.tags.length > 3 && (
              <Badge variant="outline" className="text-xs">
                +{artifact.tags.length - 3} more
              </Badge>
            )}
          </div>
        )}

        {/* Stats */}
        <div className="flex items-center justify-between text-sm text-muted-foreground">
          <div className="flex items-center space-x-4">
            <div className="flex items-center space-x-1">
              <MessageCircle className="h-4 w-4" />
              <span>{artifact.comment_count}</span>
            </div>
            {artifact.validation_avg !== undefined && (
              <div className="flex items-center space-x-1">
                <CheckCircle className="h-4 w-4 text-green-500" />
                <span>{(artifact.validation_avg * 100).toFixed(0)}%</span>
              </div>
            )}
          </div>
          <span className="text-xs">
            {new Date(artifact.created_at).toLocaleDateString()}
          </span>
        </div>

        {/* Actions */}
        {showActions && (
          <div className="flex space-x-2 pt-2">
            <Button
              variant="outline"
              size="sm"
              className="flex-1"
              onClick={() => onViewDetails?.(artifact.id)}
            >
              <FileText className="h-4 w-4 mr-1" />
              Details
            </Button>
            <Button
              variant="default"
              size="sm"
              className="flex-1"
              onClick={() => onViewDetails?.(artifact.id)}
            >
              <CheckCircle className="h-4 w-4 mr-1" />
              Validate
            </Button>
          </div>
        )}
      </CardContent>
    </Card>
  )
}
