```python
import psutil
import logging
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
# Setup logging
logging.basicConfig(filename='issue_resolver.log', level=logging.INFO,
                    format='%(asctime)s:%(levelname)s:%(message)s')
def send_alert(subject, message):
    try:
        logging.info("Sending alert email.")
        email = "youremail@example.com"
        password = "yourpassword"
        recipient = "admin@example.com"
        msg = MIMEMultipart()
        msg.attach(MIMEText(message, 'plain'))
        msg['From'] = email
        msg['To'] = recipient
        msg['Subject'] = subject
        server = smtplib.SMTP('smtp.example.com', 587)
        server.starttls()
        server.login(email, password)
        server.send_message(msg)
        server.quit()
        logging.info("Alert email sent.")
    except Exception as e:
        logging.error(f"Error sending alert email: {e}")
def resolve_high_cpu():
    cpu_usage = psutil.cpu_percent(interval=1)
    if cpu_usage > 80:
        logging.warning(f"High CPU usage detected: {cpu_usage}%.")
        send_alert("High CPU Usage Alert", f"CPU usage is at {cpu_usage}%. Immediate action required.")
def resolve_memory_leak():
    memory = psutil.virtual_memory()
    if memory.percent > 80:
        logging.warning(f"High memory usage detected: {memory.percent}%.")
        send_alert("High Memory Usage Alert", f"Memory usage is at {memory.percent}%. Immediate action required.")
def main():
    try:
        logging.info("Starting issue resolver.")
        resolve_high_cpu()
        resolve_memory_leak()
        logging.info("Issue resolver completed.")
    except Exception as e:
        logging.error(f"An error occurred: {e}")
if __name__ == "__main__":
    main()
```
