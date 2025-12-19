from flask import Flask , request , jsonify

DB_Name = {  
      "notes": 
[
    {"id": 1, "text": "Buy groceries"},
    {"id": 2, "text": "Finish Day 56 project"}
],
    "id" : 2
      }

app = Flask(__name__)

@app.route('/')
def welcome():
    return jsonify({"message" : "Welcome to the application!"})


def require_auth(func):
    def wrapper(*args, **kwargs):
        VALID_API_KEYS = ["abc123" , "xyz789"]
        #new to me this part:
        api_key = request.headers.get('X-API-Key')
        #also new to me this curl command: curl -H "X-API-Key: abc123" http://localhost:5000/notes
        if not api_key:
            return jsonify({"error" : "Missing API key"}),401
        if api_key not in VALID_API_KEYS:
            return jsonify({"error" : "Wrong API Key"}),401
        return func(*args,**kwargs)
    #i did not know this as well
    wrapper.__name__ = func.__name__
    return wrapper



@app.route('/notes')
@require_auth
def get_notes():
    return jsonify(DB_Name) , 200

@app.route('/notes' , methods = ['POST'])
@require_auth
def add_note():
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error" : "Invalid request"}) , 400
    DB_Name["id"]+=1
    DB_Name["notes"].append({"id" : DB_Name["id"],"text" : data["text"]})
    return jsonify(DB_Name) , 201
    

'''
DB_Name = {  
      "notes": 
[
    {"id": 1, "text": "Buy groceries"},
    {"id": 2, "text": "Finish Day 56 project"}
],
    "id" : 2
      }'''

@app.route("/notes/<int:id>" , methods = ['GET'])    
@require_auth    
def get_note_by_id(id):
    note = []
    for i in DB_Name["notes"]:
        if i['id'] == id:
            note.append(i)
            continue
    if note == []:
        return {f"error" : f"the note with id {id} could not be found"} , 404
    return jsonify(note) , 200


@app.route("/notes/<int:id>" , methods = ['DELETE'])    
@require_auth    
def delete_note_by_id(id):
    note = []
    for i in DB_Name["notes"]:
        if i['id'] == id:
            pass
        else: note.append(i)
    if len(note) <  len(DB_Name["notes"]):
        DB_Name['notes']= note
        return jsonify({"message" : f"id {id} was deleted successfully"}) , 200    
    return jsonify({"error" : f"the id {id} was not in the database"}) , 404




if __name__ == "__main__":
    app.run(debug=True)




