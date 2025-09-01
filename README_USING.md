# How to use (quick)

1. Create a Python venv and install requirements:
   python3.11 -m venv venv && source venv/bin/activate
   pip install --upgrade pip
   pip install -r requirements.txt

2. Create .env from .env.template:
   cp .env.template .env
   Fill HF_TOKEN, HF_USERNAME, WANDB_API_KEY, SMTP_*, SENDGRID_API_KEY etc.

3. Bootstrap git:
   git init
   git add .
   git commit -m "initial commit"
   # push to GitHub repo you create manually
   git remote add origin git@github.com:YOURUSERNAME/indian-text2video.git
   git push -u origin main

4. Run a local quick test:
   python scripts/test_prototype.py

5. To run full automation locally:
   python text_to_video.py

6. To run manager (on GPU host):
   python scripts/train_manager.py

7. Use Hugging Face Spaces to host app.py (app picks best model from HF Hub or models/best/)

