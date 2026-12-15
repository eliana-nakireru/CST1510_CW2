# Eli's COVID-19 DATA Platform

This is a web app that allows registered users to explore COVID-19 information such as cases, deaths and more and can be looked through by country and continent. It also features an AI assistant that can answer questions about the data. The app is designed for students and people eager to learn about the once-global pandemic.

**Data:** COVID-19 by country statistics API, https://disease.sh/v3/covid-19/countries


**Deployed app:** https://elis-covid-platform.streamlit.app/

## Run it


```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file). Run the tests with `python -m pytest`.


## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API and saves `DATA/raw.csv` |
| `load_data.py` | copies the CSV into the database |
| `main.py`, `pages/` | the Streamlit app: login, Data, Dashboard, Manage, Ask AI |
| `app_model/db.py` | connects to the database |
| `app_model/schema.py` | creates the tables |
| `app_model/users.py` | password hashing, register, login, user SQL |
| `app_model/records.py` | read, search, add, edit and delete the data |
| `app_model/session.py` | remembers who is logged in |
| `app_model/ai.py` | asks the AI about the data |
| `tests/` | automatic checks |