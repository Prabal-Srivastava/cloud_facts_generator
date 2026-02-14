from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# AWS Services Data
AWS_SERVICES = {
    "ec2": {
        "id": "ec2",
        "name": "Amazon EC2",
        "category": "Compute",
        "description": "Scalable virtual servers in the cloud",
        "key_features": [
            "Resizable compute capacity",
            "Multiple instance types (General, Compute, Memory, Storage optimized)",
            "Auto Scaling support",
            "Elastic IP addresses",
            "Multiple OS support (Linux, Windows)",
            "Integration with VPC"
        ],
        "pricing_notes": "Pay per hour/second for instance usage. Pricing varies by instance type, region, and OS. Reserved Instances and Spot Instances offer discounts.",
        "use_cases": ["Web hosting", "Application servers", "Batch processing", "Development environments"]
    },
    "lambda": {
        "id": "lambda",
        "name": "AWS Lambda",
        "category": "Compute",
        "description": "Serverless compute service - run code without managing servers",
        "key_features": [
            "Event-driven execution",
            "Automatic scaling",
            "Pay only for compute time",
            "Supports multiple languages (Python, Node.js, Java, Go, etc.)",
            "Built-in fault tolerance",
            "Integration with AWS services"
        ],
        "pricing_notes": "Pay per request and compute time (GB-seconds). First 1M requests/month free. Very cost-effective for intermittent workloads.",
        "use_cases": ["API backends", "Data processing", "Real-time file processing", "Scheduled tasks"]
    },
    "s3": {
        "id": "s3",
        "name": "Amazon S3",
        "category": "Storage",
        "description": "Scalable object storage for data backup, archival, and analytics",
        "key_features": [
            "99.999999999% (11 9's) durability",
            "Unlimited storage capacity",
            "Multiple storage classes (Standard, IA, Glacier)",
            "Versioning and lifecycle policies",
            "Server-side encryption",
            "Static website hosting"
        ],
        "pricing_notes": "Pay for storage used (per GB/month) and data transfer. Different pricing tiers for storage classes. First 5GB free tier.",
        "use_cases": ["Backup and restore", "Data lakes", "Static websites", "Media hosting"]
    },
    "ebs": {
        "id": "ebs",
        "name": "Amazon EBS",
        "category": "Storage",
        "description": "Block storage volumes for EC2 instances",
        "key_features": [
            "Persistent block storage",
            "Multiple volume types (SSD, HDD)",
            "Snapshot backups",
            "Encryption at rest",
            "High availability within AZ",
            "Resizable volumes"
        ],
        "pricing_notes": "Pay per GB provisioned per month. Additional charges for IOPS and snapshots. Pricing varies by volume type.",
        "use_cases": ["Database storage", "Boot volumes", "Enterprise applications", "File systems"]
    },
    "rds": {
        "id": "rds",
        "name": "Amazon RDS",
        "category": "Database",
        "description": "Managed relational database service",
        "key_features": [
            "Automated backups and patching",
            "Multiple engines (MySQL, PostgreSQL, Oracle, SQL Server, MariaDB)",
            "Multi-AZ deployment for HA",
            "Read replicas for scaling",
            "Automated monitoring",
            "Easy scaling"
        ],
        "pricing_notes": "Pay for instance hours, storage, backup storage, and data transfer. Reserved instances available for discounts.",
        "use_cases": ["Web applications", "E-commerce platforms", "Enterprise applications", "Mobile apps"]
    },
    "dynamodb": {
        "id": "dynamodb",
        "name": "Amazon DynamoDB",
        "category": "Database",
        "description": "Fully managed NoSQL database service",
        "key_features": [
            "Single-digit millisecond latency",
            "Automatic scaling",
            "Built-in security and backup",
            "Global tables for multi-region",
            "On-demand or provisioned capacity",
            "ACID transactions"
        ],
        "pricing_notes": "Pay for read/write capacity or on-demand per request. Storage charged per GB. Free tier includes 25GB storage.",
        "use_cases": ["Gaming leaderboards", "IoT data", "Mobile backends", "Session management"]
    },
    "vpc": {
        "id": "vpc",
        "name": "Amazon VPC",
        "category": "Networking",
        "description": "Isolated virtual network in AWS cloud",
        "key_features": [
            "Complete network control",
            "Subnet creation (public/private)",
            "Route tables and gateways",
            "Security groups and NACLs",
            "VPN connectivity",
            "VPC peering"
        ],
        "pricing_notes": "No charge for VPC itself. Pay for NAT Gateway, VPN connections, and data transfer.",
        "use_cases": ["Secure cloud hosting", "Hybrid cloud", "Multi-tier applications", "Development environments"]
    },
    "cloudfront": {
        "id": "cloudfront",
        "name": "Amazon CloudFront",
        "category": "Networking",
        "description": "Content delivery network (CDN) service",
        "key_features": [
            "Global edge locations",
            "Low latency content delivery",
            "DDoS protection",
            "SSL/TLS support",
            "Integration with AWS services",
            "Real-time metrics"
        ],
        "pricing_notes": "Pay for data transfer out and HTTP/HTTPS requests. Pricing varies by region. Free tier includes 50GB transfer.",
        "use_cases": ["Website acceleration", "Video streaming", "API acceleration", "Static asset delivery"]
    },
    "api-gateway": {
        "id": "api-gateway",
        "name": "Amazon API Gateway",
        "category": "Application Integration",
        "description": "Create, publish, and manage APIs at any scale",
        "key_features": [
            "RESTful and WebSocket APIs",
            "Request/response transformation",
            "Authentication and authorization",
            "Rate limiting and throttling",
            "API versioning",
            "Integration with Lambda and other services"
        ],
        "pricing_notes": "Pay per million API calls. Additional charges for data transfer. Free tier includes 1M API calls per month.",
        "use_cases": ["Microservices APIs", "Mobile backends", "Serverless applications", "API monetization"]
    },
    "sns": {
        "id": "sns",
        "name": "Amazon SNS",
        "category": "Application Integration",
        "description": "Pub/sub messaging and mobile notifications",
        "key_features": [
            "Push notifications to mobile",
            "Pub/sub messaging",
            "Multiple protocols (HTTP, Email, SMS, SQS)",
            "Message filtering",
            "Message fanout",
            "Encryption at rest"
        ],
        "pricing_notes": "Pay per million requests and per notification delivered. First 1M requests free per month.",
        "use_cases": ["Push notifications", "Event-driven architectures", "System alerts", "Workflow coordination"]
    },
    "sqs": {
        "id": "sqs",
        "name": "Amazon SQS",
        "category": "Application Integration",
        "description": "Fully managed message queuing service",
        "key_features": [
            "Standard and FIFO queues",
            "Unlimited throughput",
            "Message retention up to 14 days",
            "Dead letter queues",
            "Encryption at rest and in transit",
            "Batch operations"
        ],
        "pricing_notes": "Pay per million requests. First 1M requests free per month. FIFO queues slightly higher cost.",
        "use_cases": ["Decoupling microservices", "Job queues", "Load leveling", "Buffering requests"]
    },
    "cognito": {
        "id": "cognito",
        "name": "Amazon Cognito",
        "category": "Security",
        "description": "User authentication and authorization for web and mobile apps",
        "key_features": [
            "User pools for authentication",
            "Identity pools for AWS access",
            "Social identity providers",
            "MFA support",
            "SAML federation",
            "Advanced security features"
        ],
        "pricing_notes": "Pay per monthly active user. First 50,000 MAU free. Reduced pricing for higher volumes.",
        "use_cases": ["Mobile app authentication", "Web app login", "API authorization", "User management"]
    },
    "cloudwatch": {
        "id": "cloudwatch",
        "name": "Amazon CloudWatch",
        "category": "Management",
        "description": "Monitoring and observability service",
        "key_features": [
            "Metrics collection and monitoring",
            "Log aggregation and analysis",
            "Alarms and notifications",
            "Dashboards",
            "Events and automation",
            "Application insights"
        ],
        "pricing_notes": "Pay for custom metrics, API requests, logs ingestion, and storage. Basic monitoring free for many services.",
        "use_cases": ["Infrastructure monitoring", "Application performance", "Log analysis", "Automated responses"]
    }
}

# Project Ideas based on service combinations
PROJECT_IDEAS = [
    {
        "title": "Serverless Web Application",
        "services": ["lambda", "api-gateway", "dynamodb", "s3", "cloudfront"],
        "description": "Build a fully serverless web application with API backend, database, and static content delivery. Cost-effective and auto-scaling.",
        "architecture": "S3 + CloudFront for frontend hosting, API Gateway + Lambda for backend APIs, DynamoDB for data storage"
    },
    {
        "title": "Microservices Platform",
        "services": ["ec2", "rds", "sqs", "api-gateway", "cloudwatch"],
        "description": "Create a scalable microservices architecture with message queuing, API management, and monitoring.",
        "architecture": "EC2 instances for services, RDS for shared data, SQS for async communication, API Gateway for routing, CloudWatch for monitoring"
    },
    {
        "title": "Mobile Backend",
        "services": ["cognito", "api-gateway", "lambda", "dynamodb", "s3"],
        "description": "Complete mobile app backend with user authentication, serverless APIs, and media storage.",
        "architecture": "Cognito for user auth, API Gateway + Lambda for REST APIs, DynamoDB for app data, S3 for user uploads"
    },
    {
        "title": "Data Processing Pipeline",
        "services": ["s3", "lambda", "sqs", "dynamodb", "sns"],
        "description": "Build an event-driven data processing pipeline that processes files, queues jobs, stores results, and sends notifications.",
        "architecture": "S3 triggers Lambda on upload, SQS for job queue, Lambda processes data, DynamoDB stores results, SNS sends notifications"
    },
    {
        "title": "E-commerce Platform",
        "services": ["ec2", "rds", "s3", "cloudfront", "cognito", "sns"],
        "description": "Full-featured e-commerce platform with user management, product catalog, media delivery, and notifications.",
        "architecture": "EC2 for web servers, RDS for product/order data, S3 + CloudFront for product images, Cognito for user auth, SNS for order notifications"
    },
    {
        "title": "Static Website with Contact Form",
        "services": ["s3", "cloudfront", "lambda", "api-gateway", "ses"],
        "description": "Host a fast static website with a serverless contact form backend.",
        "architecture": "S3 + CloudFront for website hosting, API Gateway + Lambda for form processing"
    },
    {
        "title": "Video Streaming Platform",
        "services": ["s3", "cloudfront", "lambda", "dynamodb", "cognito"],
        "description": "Build a video streaming service with user authentication, content management, and CDN delivery.",
        "architecture": "S3 for video storage, CloudFront for streaming, Lambda for video processing, DynamoDB for metadata, Cognito for user access"
    },
    {
        "title": "IoT Data Collection System",
        "services": ["api-gateway", "lambda", "dynamodb", "sns", "cloudwatch"],
        "description": "Collect, process, and monitor IoT device data with real-time alerts.",
        "architecture": "API Gateway for device endpoints, Lambda for data processing, DynamoDB for time-series data, SNS for alerts, CloudWatch for monitoring"
    },
    {
        "title": "Multi-tier Web Application",
        "services": ["vpc", "ec2", "rds", "ebs", "cloudwatch"],
        "description": "Traditional multi-tier architecture with web, application, and database tiers in isolated network.",
        "architecture": "VPC with public/private subnets, EC2 in web tier, EC2 in app tier, RDS in database tier, EBS for persistent storage"
    },
    {
        "title": "Content Management System",
        "services": ["ec2", "rds", "s3", "cloudfront", "cognito"],
        "description": "Build a CMS for managing and delivering content with user access control.",
        "architecture": "EC2 for CMS application, RDS for content metadata, S3 for media files, CloudFront for content delivery, Cognito for user management"
    }
]


@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get all unique service categories"""
    categories = list(set(service['category'] for service in AWS_SERVICES.values()))
    categories.sort()
    return jsonify(categories)


@app.route('/api/services', methods=['GET'])
def get_services():
    """Get all services or filter by category"""
    category = request.args.get('category')
    
    if category:
        filtered_services = {
            k: v for k, v in AWS_SERVICES.items() 
            if v['category'] == category
        }
        return jsonify(list(filtered_services.values()))
    
    return jsonify(list(AWS_SERVICES.values()))


@app.route('/api/services/<service_id>', methods=['GET'])
def get_service(service_id):
    """Get specific service details"""
    service = AWS_SERVICES.get(service_id)
    if service:
        return jsonify(service)
    return jsonify({"error": "Service not found"}), 404


@app.route('/api/compare', methods=['POST'])
def compare_services():
    """Compare multiple services"""
    data = request.get_json()
    service_ids = data.get('service_ids', [])
    
    if not service_ids:
        return jsonify({"error": "No service IDs provided"}), 400
    
    comparison = []
    for service_id in service_ids:
        service = AWS_SERVICES.get(service_id)
        if service:
            comparison.append(service)
    
    return jsonify(comparison)


@app.route('/api/project-ideas', methods=['POST'])
def get_project_ideas():
    """Get project ideas based on selected services"""
    data = request.get_json()
    service_ids = set(data.get('service_ids', []))
    
    if not service_ids:
        return jsonify([])
    
    # Find project ideas that match any of the selected services
    matching_ideas = []
    for idea in PROJECT_IDEAS:
        idea_services = set(idea['services'])
        # If at least 2 services match, include the idea
        matching_count = len(service_ids.intersection(idea_services))
        if matching_count >= 2:
            # Add match score for sorting
            idea_with_score = idea.copy()
            idea_with_score['match_score'] = matching_count
            idea_with_score['services_matched'] = list(service_ids.intersection(idea_services))
            matching_ideas.append(idea_with_score)
    
    # Sort by match score (descending)
    matching_ideas.sort(key=lambda x: x['match_score'], reverse=True)
    
    return jsonify(matching_ideas)


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "AWS Service Comparator API"})


if __name__ == '__main__':
    app.run(debug=True, port=5000)
