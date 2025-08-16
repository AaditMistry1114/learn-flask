from flask import Flask, render_template

app = Flask(__name__)

@app.route('/') # tells Flask what to show at the homepage, also means default page.
def home():
    return render_template('index.html')

if __name__ == "__main__":
    app.run(debug=True)