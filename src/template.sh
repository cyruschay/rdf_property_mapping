#!/bin/bash
#SBATCH --job-name=OLLAMA
#SBATCH --partition=gpu
#SBATCH --output=slurm_logs/slurm-%j_output.txt    # %j: jobID
#SBATCH --error=slurm_logs/slurm-%j_error.txt
#SBATCH --time=05:00:00           # Time limit (HH:MM:SS)
#SBATCH --gres=gpu:2
#SBATCH --mem=12G                 # Memory per node

###################################################
# SETTING UP

#module load python3/3.9.2
module load ollama

# Set environmental variables (LLM API keys, NCBI keys, etc.)
#export SOME_API_KEY="some_value"

# Set conda environment
#source activate ai_env

###################################################
start_time=$SECONDS
echo "============== Slurm Job Info =============="
echo " Job ID:           $SLURM_JOB_ID"
echo " Job Name:         ${SLURM_JOB_NAME:-N/A}"
echo " User:             ${SLURM_JOB_USER:-$USER}"
echo " Account:          ${SLURM_JOB_ACCOUNT:-N/A}"
echo " Partition:        ${SLURM_JOB_PARTITION:-N/A}"
echo " Node List:        ${SLURM_JOB_NODELIST:-N/A}"
echo
echo " Submit Host:      ${SLURM_SUBMIT_HOST:-N/A}"
echo " Submit Directory: ${SLURM_SUBMIT_DIR:-N/A}"
echo " Work Directory:   $(pwd)"
echo
echo " Allocated CPUs:   $SLURM_CPUS_ON_NODE"
echo " Allocated GPUs:   $SLURM_JOB_GPUS"
echo
echo " Current Time:     $(date +%T)"
echo "============================================"


###################################################
ollama serve &
python 04_main.py


###################################################
echo "============================================"
end_time=$SECONDS
echo " Finish Time:      $(date +%T)"
echo " Time Taken:       $((end_time - start_time)) seconds"
