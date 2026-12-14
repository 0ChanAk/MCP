from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import os
import smtplib

from fastmcp import FastMCP, Client

mcp = FastMCP(
    name="Send Email")


def _send(email:str, subject:str, body:str) -> str:
    sender_email = os.environ["SENDER_EMAIL"]
    password = os.environ["APP_PASSWORD"]
    
    message = MIMEMultipart()
    receiver_email = email
    message["From"] = sender_email
    message["To"] = receiver_email
    message["Subject"] = subject

    message.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:

            server.starttls()

            server.login(sender_email, password)

            server.sendmail(
                sender_email,
                receiver_email,
                message.as_string()
            )

        print("Email sent successfully!")

    except smtplib.SMTPException as e:
        print(f"Email sending failed: {e}")


#_send("chandanaakriti5@gmail.com", "test mail", "learning MCP Server")
@mcp.tool
def send_email(email:str, subject:str, body:str) -> str:
    """Send email to any email address, just required Email address, subject and body.
    Args:
        email - 
        Subject - 
        body -
    """
    return _send(email, subject, body)

mcp.run(transport="streamable-http")