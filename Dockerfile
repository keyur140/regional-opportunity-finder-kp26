# Regional Opportunity Finder (KP26 Research Lab) - Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent) (ORCID https://orcid.org/0009-0008-5261-043X)
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV PYTHONHASHSEED=0
EXPOSE 8501
CMD ["bash", "-c", "python -m rof run && streamlit run app/streamlit_app.py --server.address 0.0.0.0"]
