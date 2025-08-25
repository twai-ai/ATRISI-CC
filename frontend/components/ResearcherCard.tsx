'use client'

import { User, PBARVector } from '@/lib/api'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import { Triangle, User as UserIcon, MessageCircle, CheckCircle } from 'lucide-react'
import { TriangleChart } from './TriangleChart'

interface ResearcherCardProps {
  user: User
  onViewProfile?: (userId: string) => void
  onRequestMentorship?: (userId: string) => void
  showActions?: boolean
}

export function ResearcherCard({ 
  user, 
  onViewProfile, 
  onRequestMentorship, 
  showActions = true 
}: ResearcherCardProps) {
  return (
    <Card className="w-full max-w-sm hover:shadow-lg transition-shadow">
      <CardHeader className="pb-3">
        <div className="flex items-center justify-between">
          <CardTitle className="text-lg font-semibold truncate">
            {user.name}
          </CardTitle>
          <div className="flex items-center space-x-1">
            <UserIcon className="h-4 w-4 text-muted-foreground" />
            {user.mentorship_available && (
              <CheckCircle className="h-4 w-4 text-green-500" title="Available for mentorship" />
            )}
          </div>
        </div>
        <p className="text-sm text-muted-foreground truncate">
          {user.email}
        </p>
      </CardHeader>
      
      <CardContent className="space-y-4">
        {/* PBAR Triangle */}
        <div className="space-y-2">
          <div className="flex items-center space-x-2">
            <Triangle className="h-4 w-4 text-primary" />
            <span className="text-sm font-medium">PBAR Profile</span>
          </div>
          <div className="flex justify-center">
            <TriangleChart pbar={user.pbar_vector} size={120} />
          </div>
          <div className="grid grid-cols-3 gap-2 text-xs text-center">
            <div>
              <div className="font-medium text-blue-600">P: {user.pbar_vector.p.toFixed(2)}</div>
              <div className="text-muted-foreground">Practicality</div>
            </div>
            <div>
              <div className="font-medium text-green-600">R: {user.pbar_vector.r.toFixed(2)}</div>
              <div className="text-muted-foreground">Reproducibility</div>
            </div>
            <div>
              <div className="font-medium text-purple-600">C: {user.pbar_vector.c.toFixed(2)}</div>
              <div className="text-muted-foreground">Credibility</div>
            </div>
          </div>
        </div>

        {/* Expertise Tags */}
        {user.expertise_tags.length > 0 && (
          <div className="space-y-2">
            <span className="text-sm font-medium">Expertise</span>
            <div className="flex flex-wrap gap-1">
              {user.expertise_tags.slice(0, 3).map((tag, index) => (
                <Badge key={index} variant="secondary" className="text-xs">
                  {tag}
                </Badge>
              ))}
              {user.expertise_tags.length > 3 && (
                <Badge variant="outline" className="text-xs">
                  +{user.expertise_tags.length - 3} more
                </Badge>
              )}
            </div>
          </div>
        )}

        {/* Actions */}
        {showActions && (
          <div className="flex space-x-2 pt-2">
            <Button
              variant="outline"
              size="sm"
              className="flex-1"
              onClick={() => onViewProfile?.(user.id)}
            >
              <UserIcon className="h-4 w-4 mr-1" />
              Profile
            </Button>
            {user.mentorship_available && (
              <Button
                variant="default"
                size="sm"
                className="flex-1"
                onClick={() => onRequestMentorship?.(user.id)}
              >
                <MessageCircle className="h-4 w-4 mr-1" />
                Mentor
              </Button>
            )}
          </div>
        )}
      </CardContent>
    </Card>
  )
}
