import Link from 'next/link';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <nav className="p-6 flex justify-between items-center">
        <h1 className="text-2xl font-bold text-indigo-600">AutoML Assistant</h1>
        <Link href="/dashboard">
          <Button>Get Started</Button>
        </Link>
      </nav>
      
      <main className="container mx-auto px-6 py-20">
        <div className="text-center mb-16">
          <h2 className="text-5xl font-bold mb-6 text-gray-800">
            Build ML Models in Minutes
          </h2>
          <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
            Upload your dataset, select your target, and let AI create the perfect model automatically.
          </p>
          <Link href="/dashboard">
            <Button size="lg" className="text-lg px-8">
              Start Building →
            </Button>
          </Link>
        </div>
        
        <div className="grid md:grid-cols-3 gap-8 mt-20">
          <FeatureCard 
            title="🚀 Automated Training"
            description="Train multiple models simultaneously and get the best performer"
          />
          <FeatureCard 
            title="📊 Deep Analysis"
            description="Automatic data analysis, preprocessing, and feature engineering"
          />
          <FeatureCard 
            title="🔍 Explainability"
            description="Understand your model decisions with SHAP and LIME"
          />
        </div>
      </main>
    </div>
  );
}

function FeatureCard({ title, description }: { title: string; description: string }) {
  return (
    <Card className="p-6 hover:shadow-lg transition-shadow">
      <h3 className="text-xl font-semibold mb-3">{title}</h3>
      <p className="text-gray-600">{description}</p>
    </Card>
  );
}
