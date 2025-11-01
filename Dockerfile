FROM python:3.11-slim

# Install cron, bash, and required tools
RUN apt-get update && apt-get install -y cron bash procps && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy project files
COPY . .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Create log file
RUN touch /var/log/cron.log

# Add cron job (every 2 minutes for testing)
RUN echo "0 5 * * 1 /usr/local/bin/python /app/ai_newsletter_agent.py >> /var/log/cron.log 2>&1" > /etc/cron.d/ai_newsletter

# Apply permissions and register cron job
RUN chmod 0644 /etc/cron.d/ai_newsletter && crontab /etc/cron.d/ai_newsletter

# Start cron and tail logs (no service command used)
CMD ["bash", "-c", "cron && echo 'Cron started successfully...' && tail -f /var/log/cron.log"]
