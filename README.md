# Cloud Native Monitoring App

A Flask-based monitoring application deployed on AWS EKS with Docker containerization.

## Overview

This application provides real-time system monitoring capabilities including CPU and memory usage metrics with a web-based dashboard. It's designed to run on Kubernetes clusters and demonstrates cloud-native deployment patterns.

## Features

- **Real-time Monitoring**: CPU and memory usage tracking
- **Web Dashboard**: Clean, responsive UI with visual metrics
- **Alert System**: Automatic warnings when resource usage exceeds 80%
- **Cloud Native**: Containerized with Docker and deployable on Kubernetes
- **Lightweight**: Optimized Docker image (55.6MB) using Alpine Linux

## Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Flask App     │────│   Docker Image   │────│   ECR Registry  │────│   EKS Cluster   │
│   (app.py)      │    │   (55.6MB)       │    │   (Push Image)  │    │   (Kubernetes)  │
└─────────────────┘    └──────────────────┘    └─────────────────┘    └─────────────────┘
                                                                 │
                                                                 ▼
                                                       ┌─────────────────┐
                                                       │   Running App   │
                                                       │   (Pods +       │
                                                       │   Service)      │
                                                       └─────────────────┘
                                                                 │
                                                                 ▼
                                                       ┌─────────────────┐
                                                       │   Load          │
                                                       │   Balancer      │
                                                       │   (External     │
                                                       │   Access)       │
                                                       └─────────────────┘

Deployment Flow:
1. Flask App → Docker Build → Optimized Image (55.6MB)
2. Docker Image → ECR Push → Container Registry
3. ECR Registry → EKS Cluster → Kubernetes Deployment
4. EKS Cluster → Running Pods → Load Balancer → External Access
```

## Prerequisites

- AWS CLI configured with appropriate permissions
- Docker installed
- kubectl installed
- Python 3.8+
- Flask and other dependencies (see requirements.txt)

## Project Structure

```
cloud_native_monitoring_app/
├── app.py                 # Main Flask application
├── Dockerfile             # Docker container definition
├── requirement.txt        # Python dependencies
├── eks.py                 # Kubernetes deployment script
├── ecr.py                 # ECR repository creation
├── deployment.yaml        # Kubernetes manifest file
├── templates/
│   └── index.html         # Web dashboard template
└── README.md              # This file
```

## Setup and Deployment

### 1. Build Docker Image

```bash
# Build the optimized Docker image
docker build -t cloud-native-monitoring-app .

# Verify image size (should be ~55.6MB)
docker images | grep cloud-native-monitoring-app
```

### 2. Push to ECR

```bash
# Create ECR repository
python3 ecr.py

# Login to ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin 173300940412.dkr.ecr.us-east-1.amazonaws.com

# Tag and push image
docker tag cloud-native-monitoring-app:latest 173300940412.dkr.ecr.us-east-1.amazonaws.com/my-cloud-native-repo:latest-small
docker push 173300940412.dkr.ecr.us-east-1.amazonaws.com/my-cloud-native-repo:latest-small
```

### 3. Deploy to EKS

#### Option A: Using AWS Console (Recommended)
1. Go to EKS service in AWS Console
2. Create cluster or use existing one
3. Add node group via console (handles IAM automatically)
4. Update kubeconfig: `aws eks update-kubeconfig --name <cluster-name>`
5. Deploy: `python3 eks.py`

#### Option B: Using CLI
```bash
# Create cluster
aws eks create-cluster --name cloud-native-cluster --region us-east-1 --role-arn <cluster-role> --resources-vpc-config subnetIds=<subnet-ids>

# Create node group
aws eks create-nodegroup --cluster-name cloud-native-cluster --nodegroup-name standard-workers --instance-types t3.micro --scaling-config minSize=1,maxSize=2,desiredSize=1

# Deploy application
python3 eks.py
```

### 4. Access the Application

```bash
# Check deployment status
kubectl get pods
kubectl get services

# Get Load Balancer URL
kubectl get service my-flask-service -o wide
```

## Configuration

### Environment Variables
- `FLASK_RUN_HOST`: Set to `0.0.0.0` for container deployment
- `HTTP_PROXY`: Proxy configuration for corporate networks

### Docker Image Optimization
- Uses `python:3.8-alpine` base image (47.4MB)
- Multi-stage build for size reduction
- Cleanup of Python cache and compiled files
- Final image size: 55.6MB

### Kubernetes Resources
- **Deployment**: 1 replica (configurable)
- **Service**: LoadBalancer type for external access
- **Container**: 5000 port exposure
- **Image**: ECR-hosted optimized image

## Monitoring Features

### Metrics Tracked
- CPU utilization percentage
- Memory utilization percentage
- Real-time updates via web interface

### Alert Thresholds
- Warning triggered at 80% CPU or memory usage
- Visual indicators in the dashboard
- Suggested scaling actions

### Web Interface
- Clean, responsive design
- Real-time metric updates
- Color-coded status indicators
- Mobile-friendly layout

## Troubleshooting

### Common Issues

#### Docker Build Issues
```bash
# Clean build if cache issues
docker build --no-cache -t cloud-native-monitoring-app .
```

#### EKS Node Group Creation
- Use AWS Console for better reliability
- Ensure IAM roles have proper permissions
- Check subnet configuration and availability
- t3.micro instances recommended for Free Tier

#### Application Deployment
```bash
# Check pod logs
kubectl logs -f <pod-name>

# Describe pod for issues
kubectl describe pod <pod-name>

# Check node status
kubectl get nodes
```

### Performance Optimization

#### Image Size Reduction
- Alpine Linux base image
- Multi-stage builds
- Package cache cleanup
- Minimal dependency footprint

#### Resource Usage
- Lightweight Flask application
- Efficient metric collection
- Minimal memory footprint
- Fast startup times

## Cost Management

### AWS Costs
- **EKS Cluster**: ~$0.10/hour
- **EC2 Instances**: t3.micro (~$0.0104/hour with Free Tier)
- **Load Balancer**: ~$0.0225/hour
- **ECR Storage**: ~$0.003/GB/month

### Cost Optimization
- Use Free Tier eligible instances (t3.micro)
- Delete resources when not in use
- Monitor usage via AWS Cost Explorer
- Consider spot instances for production

## Cleanup

To avoid ongoing charges, clean up resources:

```bash
# Delete Kubernetes deployment
kubectl delete -f deployment.yaml

# Delete EKS node group
aws eks delete-nodegroup --cluster-name cloud-native-cluster --nodegroup-name <nodegroup-name>

# Delete EKS cluster
aws eks delete-cluster --name cloud-native-cluster

# Delete ECR repository (optional)
aws ecr delete-repository --repository-name my-cloud-native-repo --force
```

## Development

### Local Development
```bash
# Install dependencies
pip install -r requirement.txt

# Run locally
flask run --host=0.0.0.0 --port=5000

# Access at http://localhost:5000
```

### Testing
```bash
# Test Docker build
docker build -t test-app .
docker run -p 5000:5000 test-app

# Test Kubernetes deployment locally (minikube)
kubectl apply -f deployment.yaml
```

## Security Considerations

- Use IAM roles with least privilege
- Enable VPC flow logs for monitoring
- Use private subnets where possible
- Regular security updates for base images
- Network policies for pod communication

## Future Enhancements

- [ ] Historical data persistence
- [ ] Multiple metric types (disk, network)
- [ ] Alert configuration via environment variables
- [ ] Integration with CloudWatch
- [ ] Horizontal Pod Autoscaler configuration
- [ ] Prometheus metrics endpoint
- [ ] Grafana dashboard integration


## Support

For issues and questions:
- Check AWS documentation for EKS configuration
- Review Docker build logs for container issues
- Use `kubectl describe` for Kubernetes troubleshooting
- Monitor AWS CloudWatch for infrastructure metrics
