'use client'

import { useQuery } from '@tanstack/react-query'
import { artifactApi, userApi } from '@/lib/api'
import { ResearcherCard } from '@/components/ResearcherCard'
import { ArtifactCard } from '@/components/ArtifactCard'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { Search, Users, FileText, TrendingUp } from 'lucide-react'

export default function HomePage() {
  const { data: artifacts, isLoading: artifactsLoading } = useQuery({
    queryKey: ['artifacts', 'recent'],
    queryFn: () => artifactApi.search({ order: 'updated_at desc', limit: 10 }).then(res => res.data),
  })

  const { data: researchers, isLoading: researchersLoading } = useQuery({
    queryKey: ['users', 'recent'],
    queryFn: () => userApi.search({ limit: 8 }).then(res => res.data),
  })

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <header className="border-b bg-card">
        <div className="container mx-auto px-4 py-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-foreground">ATRISI Community</h1>
              <p className="text-muted-foreground">Researcher collaboration platform</p>
            </div>
            <div className="flex items-center space-x-4">
              <Button variant="outline">Sign In</Button>
              <Button>Join Community</Button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        {/* Stats */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
          <div className="bg-card p-6 rounded-lg border">
            <div className="flex items-center space-x-2">
              <Users className="h-5 w-5 text-blue-500" />
              <span className="text-sm font-medium text-muted-foreground">Researchers</span>
            </div>
            <p className="text-2xl font-bold mt-2">1,247</p>
          </div>
          <div className="bg-card p-6 rounded-lg border">
            <div className="flex items-center space-x-2">
              <FileText className="h-5 w-5 text-green-500" />
              <span className="text-sm font-medium text-muted-foreground">Artifacts</span>
            </div>
            <p className="text-2xl font-bold mt-2">3,891</p>
          </div>
          <div className="bg-card p-6 rounded-lg border">
            <div className="flex items-center space-x-2">
              <TrendingUp className="h-5 w-5 text-purple-500" />
              <span className="text-sm font-medium text-muted-foreground">Validations</span>
            </div>
            <p className="text-2xl font-bold mt-2">12,456</p>
          </div>
          <div className="bg-card p-6 rounded-lg border">
            <div className="flex items-center space-x-2">
              <TrendingUp className="h-5 w-5 text-orange-500" />
              <span className="text-sm font-medium text-muted-foreground">Reproducibility</span>
            </div>
            <p className="text-2xl font-bold mt-2">87%</p>
          </div>
        </div>

        {/* Tabs */}
        <Tabs defaultValue="artifacts" className="space-y-6">
          <TabsList className="grid w-full grid-cols-2">
            <TabsTrigger value="artifacts">Recent Artifacts</TabsTrigger>
            <TabsTrigger value="researchers">Researchers</TabsTrigger>
          </TabsList>

          <TabsContent value="artifacts" className="space-y-6">
            <div className="flex items-center space-x-4">
              <div className="relative flex-1 max-w-sm">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-muted-foreground" />
                <Input
                  placeholder="Search artifacts..."
                  className="pl-10"
                />
              </div>
              <Button>Create Artifact</Button>
            </div>

            {artifactsLoading ? (
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                {[...Array(6)].map((_, i) => (
                  <div key={i} className="bg-card p-6 rounded-lg border animate-pulse">
                    <div className="h-4 bg-muted rounded mb-2"></div>
                    <div className="h-3 bg-muted rounded mb-4"></div>
                    <div className="h-20 bg-muted rounded"></div>
                  </div>
                ))}
              </div>
            ) : (
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                {artifacts?.map((artifact) => (
                  <ArtifactCard key={artifact.id} artifact={artifact} />
                ))}
              </div>
            )}
          </TabsContent>

          <TabsContent value="researchers" className="space-y-6">
            <div className="flex items-center space-x-4">
              <div className="relative flex-1 max-w-sm">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-muted-foreground" />
                <Input
                  placeholder="Search researchers..."
                  className="pl-10"
                />
              </div>
              <Button variant="outline">Filter by Expertise</Button>
            </div>

            {researchersLoading ? (
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                {[...Array(8)].map((_, i) => (
                  <div key={i} className="bg-card p-6 rounded-lg border animate-pulse">
                    <div className="h-4 bg-muted rounded mb-2"></div>
                    <div className="h-3 bg-muted rounded mb-4"></div>
                    <div className="h-20 bg-muted rounded"></div>
                  </div>
                ))}
              </div>
            ) : (
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                {researchers?.map((researcher) => (
                  <ResearcherCard
                    key={researcher.id}
                    user={researcher}
                    onViewProfile={(id) => console.log('View profile:', id)}
                    onRequestMentorship={(id) => console.log('Request mentorship:', id)}
                  />
                ))}
              </div>
            )}
          </TabsContent>
        </Tabs>
      </main>
    </div>
  )
}
