# placeholder vanna app
from flask import Flask, request, jsonify
app=Flask(__name__)
@app.post('/chat')
def chat():
    return jsonify({'query':'ok','sql':'SELECT 1','results':[{'one':1}]})
if __name__=='__main__':
    app.run(host='0.0.0.0',port=8000)
