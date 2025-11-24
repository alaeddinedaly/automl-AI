'use client';

import { useState, useEffect } from 'react';
import { Card } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import axios from 'axios';
import dynamic from 'next/dynamic';

// Dynamically import Plotly to avoid SSR issues
const Plot = dynamic(() => import('react-plotly.js'), { ssr: false });

interface ResultsViewProps {
  modelId: string | null;
}

export default function ResultsView({ modelId }: ResultsViewProps) {
  const [results, setResults] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (modelId) {
      fetchResults();
    }
  }, [modelId]);

  const fetchResults = async () => {
    setLoading(true);
    try {
      const response = await axios.get(`http://localhost:8000/api/history/${modelId}`);
      setResults(response.data);
    } catch (error) {
      console.error('Failed to fetch results:', error);
    } finally {
      setLoading(false);
    }
  };

  if (!modelId) {
    return (
      <Card className="p-8 text-center">
        <p className="text-gray-500">Please train a model first.</p>
      </Card>
    );
  }

  if (loading || !results) {
    return <div className="p-8 text-center">Loading results...</div>;
  }

  const sortedModels = [...results.results].sort((a, b) => b.test_score - a.test_score);
  const bestModel = sortedModels[0];

  return (
    <div className="space-y-8">
      <Card className="p-6 bg-green-50 border-green-200">
        <h2 className="text-2xl font-bold text-green-800 mb-2">Best Model Found!</h2>
        <p className="text-lg text-green-700">
          <span className="font-bold">{bestModel.model_name}</span> achieved the highest accuracy of{' '}
          <span className="font-bold">{(bestModel.test_score * 100).toFixed(2)}%</span>
        </p>
      </Card>

      <div className="grid md:grid-cols-2 gap-8">
        <Card className="p-6">
          <h3 className="text-xl font-semibold mb-4">Model Comparison</h3>
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Model</TableHead>
                <TableHead>Test Score</TableHead>
                <TableHead>Train Score</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {sortedModels.map((model: any) => (
                <TableRow key={model.model_name}>
                  <TableCell className="font-medium">{model.model_name}</TableCell>
                  <TableCell>{(model.test_score * 100).toFixed(1)}%</TableCell>
                  <TableCell>{(model.train_score * 100).toFixed(1)}%</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </Card>

        <Card className="p-6">
          <h3 className="text-xl font-semibold mb-4">Performance Visualization</h3>
          <div className="w-full h-[300px]">
            <Plot
              data={[
                {
                  x: sortedModels.map((m: any) => m.model_name),
                  y: sortedModels.map((m: any) => m.test_score),
                  type: 'bar',
                  marker: { color: '#4f46e5' }
                }
              ]}
              layout={{ 
                autosize: true, 
                margin: { t: 0, b: 30, l: 40, r: 0 },
                yaxis: { title: 'Accuracy' }
              }}
              useResizeHandler={true}
              style={{ width: '100%', height: '100%' }}
            />
          </div>
        </Card>
      </div>
    </div>
  );
}
