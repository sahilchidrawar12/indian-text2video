# Indian Text→Video — Auto-updating Pipeline

This repo bootstraps a full automated pipeline for building, fine-tuning, evaluating,
archiving and serving Indian text→video models. It includes:

- dataset auto-discovery & ingestion
- preprocessing & deduplication
- LoRA/DreamBooth fine-tuning wrapper
- iterative manager with evaluation & HF archival
- Gradio demo for Hugging Face Spaces
- W&B tracking and email notifications

**Important:** heavy training requires GPUs. Use local MPS for prototyping or cloud GPUs for production.

See USAGE in README_USING.md
