 #Use the smaller Alpine Python base image
FROM python:3.8-alpine

#Set proxy environment variables for pip
ENV HTTP_PROXY=http://87.254.212.120:8080
ENV NO_PROXY=localhost,127.0.0.1

#Set the working directory where the app will run
WORKDIR /app 

#Copy the requirements.txt file to the container
COPY requirement.txt . 
#Install the dependencies
RUN pip install --no-cache-dir -r requirement.txt && \
    find /root -name "*.pyc" -delete && \
    find /root -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true 

#Set the host
ENV FLASK_RUN_HOST=0.0.0.0

#Expose the port
EXPOSE 5000

#Run the app
CMD ["flask", "run", "--host", "0.0.0.0", "--port", "5000"]


