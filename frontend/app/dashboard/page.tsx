'use client';

import { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import DatasetUpload from '@/components/DatasetUpload';
import TrainingView from '@/components/TrainingView';
import ResultsView from '@/components/ResultsView';

export default function Dashboard() {
  const [activeTab, setActiveTab] = useState('upload');
  const [datasetId, setDatasetId] = useState<string | null>(null);
  const [modelId, setModelId] = useState<string | null>(null);

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-3xl font-bold mb-8">AutoML Dashboard</h1>
        
        <Tabs value={activeTab} onValueChange={setActiveTab}>
          <TabsList className="grid w-full grid-cols-4">
            <TabsTrigger value="upload">1. Upload Data</TabsTrigger>
            <TabsTrigger value="analysis">2. Analysis</TabsTrigger>
            <TabsTrigger value="training">3. Training</TabsTrigger>
            <TabsTrigger value="results">4. Results</TabsTrigger>
          </TabsList>
          
          <TabsContent value="upload">
            <DatasetUpload 
              onUploadSuccess={(id) => {
                setDatasetId(id);
                setActiveTab('training');
              }}
            />
          </TabsContent>
          
          <TabsContent value="training">
            <TrainingView 
              datasetId={datasetId}
              onTrainingComplete={(id) => {
                setModelId(id);
                setActiveTab('results');
              }}
            />
          </TabsContent>
          
          <TabsContent value="results">
            <ResultsView modelId={modelId} />
          </TabsContent>
        </Tabs>
      </div>
    </div>
  );
}
