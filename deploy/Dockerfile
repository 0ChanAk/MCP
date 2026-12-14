#### SELECT THE BASE IMAGE
FROM python:3.12-slim

#### workdir
WORKDIR /app

### copy the requirement file
COPY requirements.txt ./

#### install package
RUN pip install -r requirements.txt

## copy remaining file
COPY .env ./.env
COPY send_email_mcp_server.py ./send_email_mcp_server.py

## restart/run server
EXPOSE 8000
CMD [ "python", "send_email_mcp_server.py" ]
