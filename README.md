# Kubeflow Overview - Beginner's Guide

This guide provides a simple introduction to Kubeflow, covering installation basics and a minimal pipeline example to help you understand the end-to-end workflow.

## What is Kubeflow?

Kubeflow is an open-source platform for machine learning workflows on Kubernetes. It provides tools for:
- Building and deploying ML pipelines
- Managing experiments and model training
- Serving models in production
- Tracking metadata and artifacts

## Project Structure

```
kubeflow-overview/
├── README.md                 # This file - overview and setup instructions
├── SETUP.md                  # Detailed installation steps
├── QUICKSTART.md             # Quick reference guide
├── simple_pipeline.py        # Simple end-to-end pipeline example
├── requirements.txt          # Python dependencies
├── setup.sh                  # Automated environment setup script
├── run_pipeline.sh           # Helper script to run the pipeline
├── .gitignore                # Git ignore rules
└── venv/                     # Virtual environment (created by setup.sh)
```

## Quick Start

### Option A: Automated Setup (Recommended)

1. **Run the setup script**:
   ```bash
   ./setup.sh
   ```
   This will automatically:
   - Create a virtual environment
   - Install all dependencies
   - Verify the installation

2. **Activate the virtual environment**:
   ```bash
   source venv/bin/activate
   ```

3. **Run the example pipeline**:
   ```bash
   ./run_pipeline.sh
   ```

### Option B: Manual Setup

1. **Install Kubeflow** (see [SETUP.md](SETUP.md) for detailed instructions)

2. **Set up Python virtual environment**:
   ```bash
   # Create virtual environment
   python3 -m venv venv
   
   # Activate it
   source venv/bin/activate  # Linux/Mac
   # or
   venv\Scripts\activate     # Windows
   ```

3. **Install Python dependencies**:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Run the example pipeline**:
   ```bash
   python simple_pipeline.py
   ```

5. **Deactivate virtual environment** (when done):
   ```bash
   deactivate
   ```

## What's in the Example?

The `simple_pipeline.py` demonstrates:
- Creating Kubeflow pipeline components
- Building a simple 3-step pipeline
- Compiling the pipeline to YAML
- Submitting the pipeline for execution

The pipeline performs simple data transformations:
1. **Load Data**: Generates sample numeric data
2. **Transform Data**: Scales the numbers by multiplying by 2
3. **Save Results**: Stores the transformed output

## Next Steps

After understanding this basic example, you can:
- Add more complex data processing steps
- Integrate ML model training components
- Use persistent storage for datasets
- Connect to external data sources
- Deploy models using KServe

## Resources

- [Kubeflow Documentation](https://www.kubeflow.org/docs/)
- [Kubeflow Pipelines SDK](https://kubeflow-pipelines.readthedocs.io/)
- [Kubeflow Examples](https://github.com/kubeflow/examples)
