#!/usr/bin/env python3
"""
Script to create deployment artifact with commit information and workflow run details.
"""

import argparse
import json
import os
import sys
from pathlib import Path


def get_commit_sha(args_sha):
    """
    Get commit SHA with priority:
    1. Named argument (highest priority)
    2. COMMIT_SHA environment variable
    """
    if args_sha:
        return args_sha
    
    env_sha = os.environ.get('COMMIT_SHA')
    if env_sha:
        return env_sha
    
    return None


def get_workflow_run_id(args_run_id):
    """
    Get workflow run ID with priority:
    1. Named argument (highest priority)
    2. WORKFLOW_RUN_ID environment variable
    """
    if args_run_id:
        return args_run_id
    
    env_run_id = os.environ.get('WORKFLOW_RUN_ID')
    if env_run_id:
        return env_run_id
    
    return None


def create_artifact(commit_sha, workflow_run_id, output_path):
    """
    Create JSON artifact file with provided data.
    """
    artifact_data = {
        "commit_sha": commit_sha,
        "workflow_run_id": workflow_run_id
    }
    
    # Format JSON with 2 space indentation
    json_content = json.dumps(artifact_data, indent=2, ensure_ascii=False)
    
    # Write to file
    output_file = Path(output_path)
    output_file.write_text(json_content + '\n', encoding='utf-8')
    
    print(f"Artifact created successfully: {output_file.absolute()}")
    return output_file


def main():
    parser = argparse.ArgumentParser(
        description='Create deployment artifact with commit SHA and workflow run ID'
    )
    
    parser.add_argument(
        '--commit-sha',
        type=str,
        help='Commit SHA (overrides COMMIT_SHA environment variable)'
    )
    
    parser.add_argument(
        '--workflow-run-id',
        type=str,
        help='Workflow run ID (overrides WORKFLOW_RUN_ID environment variable)'
    )
    
    parser.add_argument(
        '--output',
        type=str,
        default='artifact.json',
        help='Output file path (default: artifact.json in current directory)'
    )
    
    args = parser.parse_args()
    
    # Get values with priority consideration
    commit_sha = get_commit_sha(args.commit_sha)
    workflow_run_id = get_workflow_run_id(args.workflow_run_id)
    
    # Check required parameters
    errors = []
    if not commit_sha:
        errors.append("Commit SHA is required (use --commit-sha or COMMIT_SHA env variable)")
    if not workflow_run_id:
        errors.append("Workflow run ID is required (use --workflow-run-id or WORKFLOW_RUN_ID env variable)")
    
    if errors:
        print("Error: Missing required parameters:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        sys.exit(1)
    
    # Create artifact
    try:
        create_artifact(commit_sha, workflow_run_id, args.output)
    except Exception as e:
        print(f"Error creating artifact: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()