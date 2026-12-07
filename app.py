from flask import Flask, render_template

app = Flask(__name__)

# Replace this with your main Vercel production URL
STOCK_APP_URL = "https://karuppu-u70gpd746-karuppu-w.vercel.app/"

@app.route("/")
def dashboard():
    return render_template("index.html", stock_url=STOCK_APP_URL)

if __name__ == "__main__":
    app.run(debug=True)
  
