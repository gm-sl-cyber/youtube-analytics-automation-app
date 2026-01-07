#BCACKEND

cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload


#FRONTEND

cd frontend
cd dashboard
npm run dev