'use client';

import { useRef, useState } from 'react';
import { Card } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Upload } from 'lucide-react';
import axios from 'axios';

interface DatasetUploadProps {
  onUploadSuccess: (datasetId: string) => void;
}

export default function DatasetUpload({ onUploadSuccess }: DatasetUploadProps) {
  const [file, setFile] = useState<File | null>(null);
  const [uploading, setUploading] = useState(false);
  const fileInputRef = useRef<HTMLInputElement | null>(null);

  const handleUpload = async () => {
    if (!file) return;
    
    setUploading(true);
    const formData = new FormData();
    formData.append('file', file);
    
    try {
      const response = await axios.post('http://localhost:8000/api/dataset/upload', formData);
      onUploadSuccess(response.data.dataset_id);
    } catch (error) {
      console.error('Upload failed:', error);
    } finally {
      setUploading(false);
    }
  };

  return (
    <Card className="p-8">
      <div className="border-2 border-dashed border-gray-300 rounded-lg p-12 text-center">
        <Upload className="mx-auto h-12 w-12 text-gray-400 mb-4" />
        <p className="text-lg mb-4">Drag & drop your dataset or click to browse</p>
        <input
          ref={fileInputRef}
          type="file"
          accept=".csv,.xlsx,.json"
          onChange={(e) => setFile(e.target.files?.[0] || null)}
          className="hidden"
        />
        <Button
          variant="outline"
          className="cursor-pointer"
          type="button"
          onClick={() => fileInputRef.current?.click()}
        >
          Select File
        </Button>
        {file && (
          <div className="mt-4">
            <p className="text-sm text-gray-600">Selected: {file.name}</p>
            <Button onClick={handleUpload} disabled={uploading} className="mt-4">
              {uploading ? 'Uploading...' : 'Upload Dataset'}
            </Button>
          </div>
        )}
      </div>
    </Card>
  );
}
