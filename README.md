# AWS Service Comparator

A full-stack web application that helps users compare AWS services by categories and discover project ideas based on service combinations.

## Features

- 📊 **Service Comparison**: Select and compare multiple AWS services side-by-side
- 🏷️ **Category Filtering**: Filter services by categories (Compute, Storage, Database, Networking, etc.)
- 💡 **Project Ideas**: Get intelligent project architecture suggestions based on selected services
- 🎨 **Modern UI**: Beautiful, responsive interface built with React and TypeScript
- ⚡ **Fast & Lightweight**: Serverless-ready architecture with Flask backend

## Architecture

### Frontend
- **React 18** with **TypeScript**
- **Vite** for fast development and building
- Modern CSS with responsive design
- Component-based architecture

### Backend
- **Flask** REST API with Python
- **CORS** enabled for local development
- Comprehensive AWS service data including:
  - Service categories
  - Key features
  - Pricing information
  - Use cases
  - Project architecture suggestions

## Getting Started

### Prerequisites
- **Python 3.8+** 
- **Node.js 16+** and npm
- A modern web browser

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create and activate a virtual environment:

**Windows:**
```powershell
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the Flask server:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The app will be available at `http://localhost:3000`

## Usage

1. **Start both servers**: Make sure both the Flask backend (port 5000) and React frontend (port 3000) are running

2. **Browse Services**: View all AWS services or filter by category using the dropdown

3. **Select Services**: Click the checkbox on service cards to select services for comparison

4. **Compare**: Click "Compare Services" to see a detailed side-by-side comparison

5. **Discover Projects**: Select 2+ services to automatically see project architecture suggestions that use those services

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| GET | `/api/categories` | Get all service categories |
| GET | `/api/services` | Get all services (optional `?category=` param) |
| GET | `/api/services/<id>` | Get specific service details |
| POST | `/api/compare` | Compare services (body: `{"service_ids": [...]}`) |
| POST | `/api/project-ideas` | Get project suggestions (body: `{"service_ids": [...]}`) |

## Project Structure

```
cloud_project_with_ai/
├── backend/
│   ├── app.py              # Flask application with API endpoints
│   ├── requirements.txt    # Python dependencies
│   └── README.md          # Backend documentation
├── frontend/
│   ├── src/
│   │   ├── App.tsx        # Main application component
│   │   ├── App.css        # Styles
│   │   ├── types.ts       # TypeScript interfaces
│   │   ├── api.ts         # API client
│   │   ├── ServiceCard.tsx       # Service display component
│   │   ├── ComparisonView.tsx    # Comparison modal
│   │   ├── ProjectIdeas.tsx      # Project suggestions
│   │   ├── main.tsx       # React entry point
│   │   └── vite-env.d.ts  # Vite types
│   ├── index.html         # HTML template
│   ├── package.json       # Node dependencies
│   ├── tsconfig.json      # TypeScript config
│   └── vite.config.ts     # Vite config
└── README.md              # This file
```

## AWS Services Included

The application includes data for the following AWS services:

**Compute**: EC2, Lambda  
**Storage**: S3, EBS  
**Database**: RDS, DynamoDB  
**Networking**: VPC, CloudFront  
**Application Integration**: API Gateway, SNS, SQS  
**Security**: Cognito  
**Management**: CloudWatch  

## Project Ideas Feature

When you select multiple services, the app suggests complete project architectures like:

- Serverless Web Applications
- Microservices Platforms
- Mobile Backends
- Data Processing Pipelines
- E-commerce Platforms
- IoT Systems
- And more!

Each suggestion includes:
- Architecture overview
- Service roles and responsibilities
- Match score showing how well it fits your selection

## Deploying to Vercel 🚀

This application is ready to deploy to Vercel!

### Quick Deploy

1. **Push to GitHub**:
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin <your-repo-url>
git push -u origin main
```

2. **Deploy on Vercel**:
   - Go to [vercel.com/new](https://vercel.com/new)
   - Import your GitHub repository
   - Click "Deploy"

That's it! Vercel will automatically:
- Deploy the Flask API as serverless functions
- Build and host the React frontend
- Provide HTTPS and global CDN

### CLI Deployment

```bash
npm install -g vercel
vercel login
vercel --prod
```

📖 **See [VERCEL_DEPLOYMENT.md](./VERCEL_DEPLOYMENT.md) for detailed instructions**

## Building for Production

### Frontend
```bash
cd frontend
npm run build
```

The optimized build will be in `frontend/dist/`

### Backend
For production deployment, consider using:
- **Vercel** (recommended - serverless)
- **Gunicorn** or **uWSGI** as the WSGI server
- **Nginx** as a reverse proxy
- Environment variables for configuration

## Future Enhancements

- [ ] Add more AWS services (Lambda Layers, ECS, EKS, etc.)
- [ ] Cost estimation calculator
- [ ] Export comparison as PDF
- [ ] Save and share comparisons
- [ ] User authentication
- [ ] Real-time AWS pricing integration
- [ ] Service dependency visualization

## Contributing

Contributions are welcome! Feel free to:
- Add more AWS services
- Enhance project idea suggestions
- Improve UI/UX
- Fix bugs
- Add tests

## License

MIT License - feel free to use this project for learning and development.

## Author

Built with ❤️ for AWS enthusiasts and cloud architects

---

**Note**: This application provides general information about AWS services. Always refer to the official AWS documentation for the most up-to-date details and pricing information.
