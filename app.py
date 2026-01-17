import psutil
from flask import Flask, render_template

app = Flask(__name__) #app is the name of the Flask application

@app.route('/')
def index():
    cpu_percent = psutil.cpu_percent()
    memory_percent = psutil.virtual_memory().percent
    Message = None
    if cpu_percent > 80 or memory_percent > 80:
        Message = "Warning: High CPU or Memory Usage detected. Please scale up your resources."
    return render_template('index.html', cpu_metric=cpu_percent, mem_metric=memory_percent, message=Message)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0') #Run the app on my local machine
    
    
        


