from flask import Flask, request, jsonify, send_from_directory
from pathlib import Path
from core import dispatch
app=Flask(__name__,static_folder=None)
front=Path(__file__).resolve().parents[1]/'frontend'
@app.route('/api/<path:path>',methods=['GET','POST','PATCH','DELETE'])
def api(path):
    code,value=dispatch(request.method,path,request.get_json(silent=True) or {},request.headers.get('Authorization','').removeprefix('Bearer '));return jsonify(value),code
@app.route('/',defaults={'path':'index.html'})
@app.route('/<path:path>')
def web(path):return send_from_directory(front,path)
if __name__=='__main__':app.run(host='0.0.0.0',port=8000,debug=False)
