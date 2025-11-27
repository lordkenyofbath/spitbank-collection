cd /mnt/user-data/outputs/streamlit_app
git init
git add app.py requirements.txt
git commit -m "Spitbank Fort Collection"
git remote add origin https://github.com/YOUR-USERNAME/spitbank-collection.git
git push -u origin main
```

That's it. Your code is on GitHub.

### Step 3: Deploy to Streamlit Cloud (2 minutes)

Go to https://share.streamlit.io → Create app

- Select your repo
- Select `app.py`
- Click Deploy

**Done.** You get a live URL immediately.

---

## **Do You Need README.md?**

No. It's nice but not required.

- GitHub doesn't need it to deploy
- Streamlit Cloud doesn't need it to run
- It just looks professional on GitHub

**Optional:** Push it if you want. Won't hurt.

---

## **The Absolute Minimum Files for Deployment**
```
github.com/your-username/spitbank-collection/
├── app.py              ← Required
└── requirements.txt    ← Required
