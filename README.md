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
├── simple_pipeline.py        # Simple end-to-end pipeline example
├── requirements.txt          # Python dependencies
└── run_pipeline.sh          # Helper script to run the pipeline
```

## Quick Start

1. **Install Kubeflow** (see [SETUP.md](SETUP.md) for detailed instructions)
2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the example pipeline**:
   ```bash
   python simple_pipeline.py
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
