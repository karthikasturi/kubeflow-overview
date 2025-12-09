# Kubeflow Pipeline Example - Quick Reference

## Overview
This example demonstrates a simple 3-component pipeline:
1. **Load Data** → Generates sample numeric data
2. **Transform Data** → Scales the data by a factor
3. **Save Results** → Displays statistics and output

## Architecture
```
┌─────────────────┐
│   Load Data     │  Generates [1, 2, 3, ..., n]
│  (Component 1)  │
└────────┬────────┘
         │ List[float]
         ▼
┌─────────────────┐
│ Transform Data  │  Multiplies each value by scale_factor
│  (Component 2)  │
└────────┬────────┘
         │ List[float]
         ▼
┌─────────────────┐
│  Save Results   │  Calculates statistics & prints output
│  (Component 3)  │
└─────────────────┘
```

## Quick Start

### 1. Set Up Virtual Environment
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Upgrade pip
pip install --upgrade pip
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Pipeline
```bash
# Using the helper script (handles venv automatically)
./run_pipeline.sh

# Or directly with Python (make sure venv is activated)
python simple_pipeline.py
```

### 4. Deactivate Virtual Environment (when done)
```bash
deactivate
```

### 3. View in Kubeflow UI
- Open http://localhost:8080
- Navigate to "Pipelines" or "Experiments"
- Find your run: "beginner-demo" experiment

## Understanding the Code

### Component Definition
```python
@dsl.component(base_image="python:3.9")
def my_component(input_param: str) -> str:
    # Component logic here
    return output_value
```

### Pipeline Definition
```python
@dsl.pipeline(name="My Pipeline")
def my_pipeline(param1: int):
    # Step 1: Run first component
    task1 = component1(param=param1)
    
    # Step 2: Use output from task1
    task2 = component2(input_data=task1.output)
```

### Pipeline Compilation
```python
from kfp import compiler

compiler.Compiler().compile(
    pipeline_func=my_pipeline,
    package_path="pipeline.yaml"
)
```

### Pipeline Execution
```python
from kfp.client import Client

client = Client(host="http://localhost:8080")
run = client.create_run_from_pipeline_func(
    my_pipeline,
    arguments={"param1": 10},
    experiment_name="my-experiment"
)
```

## Customization

### Modify Pipeline Parameters
Edit `simple_pipeline.py` and change the arguments in `run_pipeline()`:
```python
arguments={
    "sample_size": 20,      # Generate 20 data points
    "scale_factor": 5.0,    # Scale by 5x
    "output_message": "Custom message"
}
```

### Add New Components
1. Define a new component function:
```python
@dsl.component(base_image="python:3.9")
def new_component(input_data: List[float]) -> List[float]:
    # Your logic here
    return processed_data
```

2. Add it to the pipeline:
```python
@dsl.pipeline(name="Extended Pipeline")
def extended_pipeline():
    load_task = load_data(sample_size=10)
    transform_task = transform_data(
        input_data=load_task.output,
        scale_factor=2.0
    )
    new_task = new_component(input_data=transform_task.output)
    save_task = save_results(data=new_task.output)
```

## Troubleshooting

### "Cannot connect to Kubeflow"
- Ensure Kubeflow is running: `kubectl get pods -n kubeflow`
- Check port forwarding: `kubectl port-forward -n kubeflow svc/ml-pipeline-ui 8080:80`

### "Module 'kfp' not found"
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # Linux/Mac

# Install/reinstall the package
pip install kfp==2.15.2

# Verify installation
python -c "import kfp; print(kfp.__version__)"
```

### Pipeline compilation succeeds but submission fails
- The pipeline YAML is generated successfully
- Upload manually: Kubeflow UI → Pipelines → Upload Pipeline
- Select the `simple_pipeline.yaml` file

### View component logs
In Kubeflow UI:
1. Go to your run
2. Click on a component box
3. Select "Logs" tab

## Key Concepts

### Components
- Reusable, self-contained pieces of code
- Defined with `@dsl.component` decorator
- Run in their own container
- Have typed inputs and outputs

### Pipeline
- Orchestrates multiple components
- Defined with `@dsl.pipeline` decorator
- Manages data flow between components
- Can have parameters passed at runtime

### Compilation
- Converts Python code to Kubernetes-native YAML
- YAML can be version controlled
- Can be executed on any Kubeflow cluster

### Execution
- Pipeline runs in Kubernetes pods
- Each component runs in isolation
- Outputs are passed between components automatically
- Full execution history tracked in Kubeflow

## Next Steps
- Add data validation components
- Integrate actual ML model training
- Use persistent volumes for large datasets
- Add conditional execution logic
- Implement parallel execution of independent steps
- Add metrics and visualizations

## Resources
- [KFP SDK Documentation](https://kubeflow-pipelines.readthedocs.io/)
- [Component Examples](https://github.com/kubeflow/pipelines/tree/master/samples)
- [Best Practices](https://www.kubeflow.org/docs/components/pipelines/best-practices/)
