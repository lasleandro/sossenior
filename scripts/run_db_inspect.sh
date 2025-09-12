#!/bin/bash

# Script to inspect the SOS Senior database
# Activates conda environment and runs the inspection script

echo "🚀 Starting SOS Senior Database Inspection"
echo "==========================================="

# Check if conda is available
if ! command -v conda &> /dev/null; then
    echo "❌ Conda not found. Please install conda or activate it manually."
    exit 1
fi

# Initialize conda for bash (needed for conda activate to work in scripts)
eval "$(conda shell.bash hook)"

# Activate the sos environment
echo "🔧 Activating conda environment 'sos'..."
if conda activate sos; then
    echo "✅ Environment 'sos' activated successfully"
    echo ""
    
    # Run the database inspection script
    echo "🔍 Running database inspection..."
    python inspect_database.py
    
    echo ""
    echo "🏁 Database inspection completed!"
else
    echo "❌ Failed to activate conda environment 'sos'"
    echo "Make sure the environment exists. You can create it with:"
    echo "conda create -n sos python=3.11"
    echo "conda activate sos"
    echo "pip install -r requirements.txt"
    exit 1
fi
