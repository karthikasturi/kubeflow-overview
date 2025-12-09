# Kubeflow Installation Guide

This guide covers basic installation steps for Kubeflow on local and generic Kubernetes environments.

## Prerequisites

- **Kubernetes cluster** (v1.25 or later, v1.28+ recommended)
- **kubectl** configured to access your cluster
- **Python 3.8+** for running pipelines
- At least 8GB RAM and 4 CPUs available

## Important Notes for Version 2.15.0

**⚠️ Key Changes in Kubeflow Pipelines 2.15.0:**

1. **Default Object Store Changed**: The default deployment now uses **SeaweedFS** instead of MinIO (MinIO is still fully supported)
2. **Database Migration**: If upgrading from versions prior to 2.15.0, an automated database index migration will run (backup your production databases first!)
3. **Gorm Backend Upgrade**: Major upgrade to Gorm v2 backend

For fresh installations, these changes are handled automatically. For upgrades, please refer to the [official upgrade guide](https://github.com/kubeflow/pipelines/blob/release-2.15/CHANGELOG.md).

---

## Option 1: Minikube (Local Demo)

Perfect for learning and testing Kubeflow locally on your laptop.

### Step 1: Install Minikube

```bash
# Linux
curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
sudo install minikube-linux-amd64 /usr/local/bin/minikube

# macOS
brew install minikube

# Verify installation
minikube version
```

### Step 2: Start Minikube with Sufficient Resources

```bash
# Start with recommended resources for Kubeflow
minikube start --cpus=4 --memory=8192 --disk-size=40g --kubernetes-version=v1.28.0

# Verify cluster is running
kubectl get nodes
```

### Step 3: Install Kubeflow

There are several installation methods. Here's the simplest using manifest files:

```bash
# Export Kubeflow version (Latest stable release)
export PIPELINE_VERSION=2.15.0

# Install Kubeflow Pipelines
kubectl apply -k "github.com/kubeflow/pipelines/manifests/kustomize/cluster-scoped-resources?ref=$PIPELINE_VERSION"
kubectl wait --for condition=established --timeout=60s crd/applications.app.k8s.io
kubectl apply -k "github.com/kubeflow/pipelines/manifests/kustomize/env/platform-agnostic?ref=$PIPELINE_VERSION"
```

### Step 4: Wait for Pods to be Ready

```bash
# Monitor pod status (wait until all are Running)
kubectl get pods -n kubeflow

# This may take 5-10 minutes
watch kubectl get pods -n kubeflow
```

### Step 5: Access Kubeflow Dashboard

```bash
# Port-forward to access the UI
kubectl port-forward -n kubeflow svc/ml-pipeline-ui 8080:80

# Open in browser: http://localhost:8080
```

---

## Option 2: Generic Kubernetes Cluster

Use this if you have an existing Kubernetes cluster (on-premises, cloud, or managed).

### Step 1: Verify Cluster Access

```bash
# Check kubectl is configured
kubectl cluster-info

# Verify you have admin permissions
kubectl auth can-i create deployments --all-namespaces
```

### Step 2: Install Kubeflow Pipelines

```bash
# Set the version (Latest stable release)
export PIPELINE_VERSION=2.15.0

# Apply cluster-scoped resources
kubectl apply -k "github.com/kubeflow/pipelines/manifests/kustomize/cluster-scoped-resources?ref=$PIPELINE_VERSION"

# Wait for CRDs to be established
kubectl wait --for condition=established --timeout=60s crd/applications.app.k8s.io

# Apply environment-specific resources
kubectl apply -k "github.com/kubeflow/pipelines/manifests/kustomize/env/platform-agnostic?ref=$PIPELINE_VERSION"
```

### Step 3: Verify Installation

```bash
# Check all pods are running in kubeflow namespace
kubectl get pods -n kubeflow

# Check services
kubectl get svc -n kubeflow
```

### Step 4: Access the UI

**Option A: Port Forward (Development)**
```bash
kubectl port-forward -n kubeflow svc/ml-pipeline-ui 8080:80
# Access at: http://localhost:8080
```

**Option B: LoadBalancer (Production)**
```bash
# Patch the service to use LoadBalancer
kubectl patch svc ml-pipeline-ui -n kubeflow -p '{"spec": {"type": "LoadBalancer"}}'

# Get external IP (may take a few minutes)
kubectl get svc ml-pipeline-ui -n kubeflow
```

**Option C: Ingress (Production with Domain)**
```yaml
# Create an Ingress resource (save as kubeflow-ingress.yaml)
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: kubeflow-ingress
  namespace: kubeflow
spec:
  rules:
  - host: kubeflow.yourdomain.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: ml-pipeline-ui
            port:
              number: 80
```

Apply the ingress:
```bash
kubectl apply -f kubeflow-ingress.yaml
```

---

## Verification Commands

After installation, verify everything is working:

```bash
# 1. Check all Kubeflow pods are running
kubectl get pods -n kubeflow

# Expected output: All pods should show STATUS "Running" or "Completed"

# 2. Check Kubeflow services
kubectl get svc -n kubeflow

# Key services to look for:
# - ml-pipeline
# - ml-pipeline-ui
# - metadata-grpc-service

# 3. Check persistent volume claims (if using storage)
kubectl get pvc -n kubeflow

# 4. View logs of key services (if troubleshooting)
kubectl logs -n kubeflow -l app=ml-pipeline
kubectl logs -n kubeflow -l app=ml-pipeline-ui

# 5. Test API connectivity
kubectl port-forward -n kubeflow svc/ml-pipeline 8888:8888
# API should be accessible at http://localhost:8888
```

---

## Install Kubeflow Pipelines SDK

To create and submit pipelines from your local machine:

```bash
# Create and activate a virtual environment (recommended)
python3 -m venv kubeflow-venv
source kubeflow-venv/bin/activate  # Linux/Mac
# or
# kubeflow-venv\Scripts\activate   # Windows

# Upgrade pip
pip install --upgrade pip

# Install the SDK (Latest stable version)
pip install kfp==2.15.2

# Verify installation
python -c "import kfp; print(kfp.__version__)"

# When done, deactivate the virtual environment
# deactivate
```

---

## Troubleshooting

### Pods Not Starting

```bash
# Check pod details
kubectl describe pod <pod-name> -n kubeflow

# Check events
kubectl get events -n kubeflow --sort-by='.lastTimestamp'
```

### Insufficient Resources

```bash
# If using Minikube, increase resources
minikube stop
minikube delete
minikube start --cpus=6 --memory=12288 --disk-size=50g
```

### Connection Issues

```bash
# Check if port-forward is active
ps aux | grep "port-forward"

# Restart port-forward if needed
kubectl port-forward -n kubeflow svc/ml-pipeline-ui 8080:80
```

### Clean Reinstall

```bash
# Delete Kubeflow completely
kubectl delete namespace kubeflow

# For Minikube, you can also reset the cluster
minikube delete
minikube start --cpus=4 --memory=8192 --disk-size=40g
```

---

## Next Steps

Once Kubeflow is installed and verified:

1. Run the example pipeline: `python simple_pipeline.py`
2. Explore the Kubeflow UI at http://localhost:8080
3. Check out the [official Kubeflow tutorials](https://www.kubeflow.org/docs/started/)
4. Build your own custom pipelines

---

## Notes

- **Minikube** is great for learning but not for production workloads
- For production, use a managed Kubernetes service or a properly configured cluster
- Consider using **Kubeflow full deployment** (includes notebook servers, training operators, etc.) for advanced use cases
- The examples here use Kubeflow Pipelines standalone, which is the most commonly used component

---

## Additional Resources

- [Kubeflow Official Documentation](https://www.kubeflow.org/docs/)
- [Kubeflow Pipelines GitHub](https://github.com/kubeflow/pipelines)
- [Kubeflow Community](https://www.kubeflow.org/docs/about/community/)
