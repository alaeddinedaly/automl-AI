# AutoML Assistant

A full-stack AutoML Assistant that automatically creates optimal ML models from user datasets.

## 🚀 How to Run

### Option 1: Docker (Recommended)
1. Ensure you have Docker and Docker Compose installed.
2. Run the following command in the project root:
   ```bash
   docker-compose up --build
   ```
3. Access the application:
   - Frontend: [http://localhost:3000](http://localhost:3000)
   - Backend API: [http://localhost:8000](http://localhost:8000)
   - API Docs: [http://localhost:8000/docs](http://localhost:8000/docs)

### Option 2: Manual Setup

#### Backend
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the server:
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

#### Frontend
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```

## 🔑 API Keys & Environment Variables
- **No API keys are required.** This project uses local libraries (scikit-learn, pandas) and does not rely on external paid APIs.
- **No `.env` file is required** for the default setup. The application is pre-configured to run on localhost ports 3000 and 8000.

## 🛠️ Tech Stack
- **Frontend**: Next.js 14, TailwindCSS, shadcn/ui
- **Backend**: FastAPI, scikit-learn, pandas
- **Deployment**: Docker
