# Titanic Survivor Prediction - Full Stack Application

A complete machine learning web application that predicts Titanic passenger survival using a FastAPI backend and React frontend. This project demonstrates modern full-stack development practices with ML model deployment.

## 🚀 Project Overview

This application predicts the likelihood of survival for Titanic passengers based on historical data and passenger characteristics. It features:

- **Backend**: FastAPI with scikit-learn ML model
- **Frontend**: React 19 + TypeScript with Vite
- **ML Model**: Logistic regression with feature engineering
- **Data Processing**: Automated handling of missing values and categorical encoding

## 📋 Features

- **Real-time Predictions**: Get survival probability instantly
- **Interactive Form**: User-friendly passenger data input
- **Professional UI**: Modern React interface with responsive design
- **RESTful API**: Well-documented FastAPI endpoints
- **Model Pipeline**: Complete preprocessing and prediction pipeline
- **Error Handling**: Robust error handling and validation

## 🛠️ Technology Stack

### Backend
- **FastAPI**: Modern, fast web framework for APIs
- **scikit-learn**: Machine learning model training and prediction
- **pandas**: Data manipulation and analysis
- **uvicorn**: ASGI server for serving the API

### Frontend
- **React 19**: Latest React with modern features
- **TypeScript**: Type-safe JavaScript development
- **Vite**: Fast build tool and development server
- **CSS3**: Modern styling with responsive design

## 📁 Project Structure

```
titanic-fullstack/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py          # FastAPI application
│   │   ├── predict.py       # ML prediction logic
│   │   └── schemas.py       # Pydantic models
│   ├── model/
│   │   ├── train.py         # Model training script
│   │   ├── train.csv        # Training data
│   │   └── titanic_pipeline.joblib  # Trained model
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   └── PassengerForm.tsx
│   │   ├── lib/
│   │   │   └── api.ts       # API client
│   │   ├── App.tsx          # Main React component
│   │   └── styles.css       # Application styles
│   ├── package.json         # Node.js dependencies
│   ├── vite.config.ts       # Vite configuration
│   └── tsconfig.json        # TypeScript configuration
└── README.md               # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the server**:
   ```bash
   uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
   ```

The API will be available at `http://localhost:8000`
- API docs: `http://localhost:8000/docs`
- Health check: `http://localhost:8000/health`

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start development server**:
   ```bash
   npm run dev
   ```

The frontend will be available at `http://localhost:5173`

## 📊 Machine Learning Model

The model uses a logistic regression classifier trained on the famous Titanic dataset with the following features:

### Input Features
- **Pclass**: Passenger class (1st, 2nd, 3rd)
- **Sex**: Gender (male/female)
- **Age**: Age in years
- **SibSp**: Number of siblings/spouses aboard
- **Parch**: Number of parents/children aboard
- **Fare**: Passenger fare
- **Embarked**: Port of embarkation (C, Q, S)

### Model Pipeline
1. **Missing Value Imputation**: Automatic handling of missing data
2. **Feature Engineering**: Creation of derived features
3. **Categorical Encoding**: One-hot encoding for categorical variables
4. **Scaling**: Feature normalization for optimal performance

### Performance
- **Training Accuracy**: ~81%
- **Cross-validation Score**: ~80%
- **Model**: Logistic Regression with L2 regularization

## 🔧 API Endpoints

### `GET /health`
Health check endpoint to verify server status.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2025-01-13T10:30:00Z"
}
```

### `POST /predict`
Predict survival probability for a passenger.

**Request Body:**
```json
{
  "pclass": 1,
  "sex": "female",
  "age": 29,
  "sibsp": 0,
  "parch": 0,
  "fare": 211.3375,
  "embarked": "S"
}
```

**Response:**
```json
{
  "survival_probability": 0.92,
  "prediction": "survived",
  "confidence": "high"
}
```

## 🧪 Testing

### Backend Testing
```bash
cd backend
python -c "from app.main import app; print('Backend imports successfully!')"
```

### Frontend Testing
```bash
cd frontend
npm run build  # Test build process
npm run preview  # Preview production build
```

## 🌐 Deployment Options

### Local Development
- Backend: `uvicorn app.main:app --reload --port 8000`
- Frontend: `npm run dev`

### Production Build
- Backend: `uvicorn app.main:app --host 0.0.0.0 --port 8000`
- Frontend: `npm run build && npm run preview`

### Docker Deployment
```dockerfile
# Example Dockerfile for backend
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📧 Contact

- **Developer**: Your Name
- **Email**: your.email@example.com
- **GitHub**: [@yourusername](https://github.com/yourusername)
- **LinkedIn**: [Your LinkedIn](https://linkedin.com/in/yourprofile)

## 🙏 Acknowledgments

- Titanic dataset from Kaggle
- FastAPI framework for the excellent documentation
- React team for the amazing frontend library
- scikit-learn for machine learning capabilities

---

⭐ **Star this repository if you found it helpful!**