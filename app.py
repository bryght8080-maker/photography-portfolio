from flask import Flask, render_template
import os

app = Flask(__name__)

@app.route('/')
def home():
    # This tells Python to look inside your static/images folder
    image_folder = os.path.join('static', 'images')
    
    # This lists all your photos so the HTML can see them
    images = [img for img in os.listdir(image_folder) if img.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    return render_template('index.html', images=images)

if __name__ == '__main__':
    app.run(debug=True)