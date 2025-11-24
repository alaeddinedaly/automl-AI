'use client';

import { useState, useEffect } from 'react';
import { Card } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Label } from '@/components/ui/label';
import axios from 'axios';

interface TrainingViewProps {
  datasetId: string | null;
  onTrainingComplete: (modelId: string) => void;
}

export default function TrainingView({ datasetId, onTrainingComplete }: TrainingViewProps) {
  const [columns, setColumns] = useState<string[]>([]);
  const [target, setTarget] = useState<string>('');
  const [loading, setLoading] = useState(false);
  const [training, setTraining] = useState(false);

  useEffect(() => {
    if (datasetId) {
      fetchColumns();
    }
  }, [datasetId]);

  const fetchColumns = async () => {
    try {
      const response = await axios.get(`http://localhost:8000/api/dataset/${datasetId}/columns`);
      setColumns(response.data.columns);
    } catch (error) {
      console.error('Failed to fetch columns:', error);
    }
  };

  const startTraining = async () => {
    if (!datasetId || !target) return;
    
    setTraining(true);
    try {
      const response = await axios.post('http://localhost:8000/api/training/start', {
        dataset_id: datasetId,
        target_column: target
      });
      onTrainingComplete(response.data.model_id);
    } catch (error) {
      console.error('Training failed:', error);
    } finally {
      setTraining(false);
    }
  };

  if (!datasetId) {
    return (
      <Card className="p-8 text-center">
        <p className="text-gray-500">Please upload a dataset first.</p>
      </Card>
    );
  }

  return (
    <Card className="p-8">
      <h2 className="text-2xl font-bold mb-6">Model Training Configuration</h2>
      
      <div className="space-y-6 max-w-md">
        <div className="space-y-2">
          <Label>Select Target Column</Label>
          <Select onValueChange={setTarget} value={target}>
            <SelectTrigger>
              <SelectValue placeholder="Select the column to predict" />
            </SelectTrigger>
            <SelectContent>
              {columns.map((col) => (
                <SelectItem key={col} value={col}>
                  {col}
                </SelectItem>
              ))}
            </SelectContent>
          </Select>
          <p className="text-sm text-gray-500">
            This is the value your model will learn to predict.
          </p>
        </div>

        <Button 
          onClick={startTraining} 
          disabled={!target || training}
          className="w-full"
          size="lg"
        >
          {training ? 'Training Models...' : 'Start Auto-Training'}
        </Button>
        
        {training && (
          <div className="p-4 bg-blue-50 text-blue-700 rounded-md">
            <p className="font-semibold">Training in progress...</p>
            <p className="text-sm">We are training multiple models (Random Forest, XGBoost, etc.) to find the best one for your data.</p>
          </div>
        )}
      </div>
    </Card>
  );
}
