#!/usr/bin/env python3
"""
Simple Kubeflow Pipeline Example
=================================

This script demonstrates a basic end-to-end Kubeflow pipeline with three components:
1. Load sample data
2. Transform the data (simple scaling operation)
3. Save/print the results

The pipeline uses Kubeflow Pipelines SDK v2 syntax with the @dsl.component decorator.
"""

from kfp import dsl
from kfp import compiler
from kfp.client import Client
from typing import List
import json


# ============================================================================
# COMPONENT 1: Load Sample Data
# ============================================================================
@dsl.component(
    base_image="python:3.9",
    packages_to_install=[]
)
def load_data(sample_size: int) -> List[float]:
    """
    Generates sample numeric data for demonstration.
    
    Args:
        sample_size: Number of data points to generate
        
    Returns:
        List of sample numbers
    """
    import json
    
    # Generate simple sample data: numbers from 1 to sample_size
    data = [float(i) for i in range(1, sample_size + 1)]
    
    print(f"📊 Generated {len(data)} data points")
    print(f"Sample data: {data[:5]}..." if len(data) > 5 else f"Sample data: {data}")
    
    return data


# ============================================================================
# COMPONENT 2: Transform Data
# ============================================================================
@dsl.component(
    base_image="python:3.9",
    packages_to_install=[]
)
def transform_data(input_data: List[float], scale_factor: float) -> List[float]:
    """
    Transforms input data by scaling each value.
    
    Args:
        input_data: List of numbers to transform
        scale_factor: Multiplier for scaling the data
        
    Returns:
        Transformed data (each value multiplied by scale_factor)
    """
    # Apply simple transformation: multiply each value by scale_factor
    transformed = [x * scale_factor for x in input_data]
    
    print(f"🔄 Transformed {len(input_data)} data points")
    print(f"Scale factor: {scale_factor}")
    print(f"Original sample: {input_data[:3]}...")
    print(f"Transformed sample: {transformed[:3]}...")
    
    return transformed


# ============================================================================
# COMPONENT 3: Save Results
# ============================================================================
@dsl.component(
    base_image="python:3.9",
    packages_to_install=[]
)
def save_results(data: List[float], output_message: str) -> str:
    """
    Saves/displays the final results.
    
    Args:
        data: The transformed data to save
        output_message: Custom message to include in output
        
    Returns:
        Summary message of the operation
    """
    import statistics
    
    # Calculate some basic statistics
    mean_val = statistics.mean(data)
    max_val = max(data)
    min_val = min(data)
    
    # Create summary
    summary = f"""
    ✅ Pipeline Results
    ==================
    {output_message}
    
    📈 Statistics:
    - Total data points: {len(data)}
    - Mean value: {mean_val:.2f}
    - Min value: {min_val:.2f}
    - Max value: {max_val:.2f}
    
    📋 Sample output: {data[:5]}...
    """
    
    print(summary)
    
    return summary


# ============================================================================
# PIPELINE DEFINITION
# ============================================================================
@dsl.pipeline(
    name="Simple Data Transformation Pipeline",
    description="A beginner-friendly pipeline that loads, transforms, and saves data"
)
def simple_pipeline(
    sample_size: int = 10,
    scale_factor: float = 2.0,
    output_message: str = "Data transformation completed successfully!"
):
    """
    Main pipeline that orchestrates the three components.
    
    Args:
        sample_size: Number of data points to generate (default: 10)
        scale_factor: Scaling factor for transformation (default: 2.0)
        output_message: Custom message for output (default: success message)
    """
    
    # Step 1: Load the data
    # This component generates sample numeric data
    load_task = load_data(sample_size=sample_size)
    
    # Step 2: Transform the data
    # This component takes the output from load_data and scales it
    # Note: We access the output using load_task.output
    transform_task = transform_data(
        input_data=load_task.output,
        scale_factor=scale_factor
    )
    
    # Step 3: Save/display the results
    # This component takes the transformed data and prints statistics
    save_task = save_results(
        data=transform_task.output,
        output_message=output_message
    )
    
    # The pipeline automatically manages the data flow between components
    # Each component runs only after its dependencies are complete


# ============================================================================
# COMPILATION
# ============================================================================
def compile_pipeline(output_file: str = "simple_pipeline.yaml"):
    """
    Compiles the pipeline into a YAML file that Kubeflow can execute.
    
    Args:
        output_file: Name of the output YAML file
    """
    print(f"📦 Compiling pipeline to {output_file}...")
    
    # Compile the pipeline to YAML format
    compiler.Compiler().compile(
        pipeline_func=simple_pipeline,
        package_path=output_file
    )
    
    print(f"✅ Pipeline compiled successfully!")
    print(f"   Output file: {output_file}")
    return output_file


# ============================================================================
# PIPELINE EXECUTION
# ============================================================================
def run_pipeline(
    host: str = "http://localhost:8080",
    experiment_name: str = "simple-demo-experiment",
    run_name: str = "simple-data-transformation-run"
):
    """
    Submits the compiled pipeline to Kubeflow for execution.
    
    Args:
        host: URL of the Kubeflow Pipelines API
        experiment_name: Name of the experiment to organize runs
        run_name: Name for this specific pipeline run
    """
    print(f"🚀 Submitting pipeline to Kubeflow...")
    print(f"   Host: {host}")
    print(f"   Experiment: {experiment_name}")
    print(f"   Run name: {run_name}")
    
    try:
        # Create a client to connect to Kubeflow Pipelines
        client = Client(host=host)
        
        # Create or get the experiment
        try:
            experiment = client.create_experiment(name=experiment_name)
            print(f"✅ Created new experiment: {experiment_name}")
        except Exception:
            # Experiment already exists, get it
            experiment = client.get_experiment(experiment_name=experiment_name)
            print(f"📂 Using existing experiment: {experiment_name}")
        
        # Submit the pipeline run with parameters
        run = client.create_run_from_pipeline_func(
            simple_pipeline,
            arguments={
                "sample_size": 15,
                "scale_factor": 3.0,
                "output_message": "Demo pipeline executed via SDK!"
            },
            experiment_name=experiment_name,
            run_name=run_name
        )
        
        print(f"✅ Pipeline run submitted successfully!")
        print(f"   Run ID: {run.run_id}")
        print(f"   Run link: {host}/#/runs/details/{run.run_id}")
        print(f"\n💡 View the pipeline execution in the Kubeflow UI")
        
        return run
        
    except Exception as e:
        print(f"❌ Error submitting pipeline: {e}")
        print(f"\n💡 Make sure:")
        print(f"   1. Kubeflow is running")
        print(f"   2. Port forwarding is active: kubectl port-forward -n kubeflow svc/ml-pipeline-ui 8080:80")
        print(f"   3. The host URL is correct: {host}")
        raise


# ============================================================================
# MAIN EXECUTION
# ============================================================================
def main():
    """
    Main function that demonstrates the complete workflow:
    1. Compile the pipeline
    2. Submit it to Kubeflow for execution
    """
    print("=" * 70)
    print("   KUBEFLOW PIPELINE DEMO")
    print("   Simple End-to-End Example")
    print("=" * 70)
    print()
    
    # Step 1: Compile the pipeline
    print("STEP 1: Compiling Pipeline")
    print("-" * 70)
    pipeline_file = compile_pipeline()
    print()
    
    # Step 2: Submit the pipeline to Kubeflow
    print("STEP 2: Submitting Pipeline to Kubeflow")
    print("-" * 70)
    
    # Option A: Run on Kubeflow (requires active Kubeflow instance)
    try:
        run = run_pipeline(
            host="http://localhost:8080",
            experiment_name="beginner-demo",
            run_name="simple-transformation-demo"
        )
    except Exception as e:
        print(f"\n⚠️  Could not connect to Kubeflow.")
        print(f"   The pipeline has been compiled to: {pipeline_file}")
        print(f"   You can upload this YAML file manually to the Kubeflow UI.")
        print(f"\n📖 To upload manually:")
        print(f"   1. Open Kubeflow UI: http://localhost:8080")
        print(f"   2. Go to 'Pipelines' → 'Upload Pipeline'")
        print(f"   3. Select the file: {pipeline_file}")
        print(f"   4. Create a run from the uploaded pipeline")
    
    print()
    print("=" * 70)
    print("   Demo Complete!")
    print("=" * 70)


if __name__ == "__main__":
    main()
