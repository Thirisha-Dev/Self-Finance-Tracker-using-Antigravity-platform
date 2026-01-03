from flask import Flask, render_template, jsonify, request
from products import PRODUCTS
from chatbot import generate_chat_response
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/products')
def get_products():
    return jsonify(PRODUCTS)

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')
    if not user_message:
        return jsonify({"error": "No message provided"}), 400
    
    response = generate_chat_response(user_message)
    return jsonify({"response": response})

if __name__ == '__main__':
    app.run(debug=True)
