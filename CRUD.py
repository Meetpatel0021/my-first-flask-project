from flask import Flask , request , jsonify
app=Flask(__name__)

tasks=[]

@app.route("/tasks",methods=["GET"])
def get_tasks():
    return jsonify(tasks)

@app.route("/tasks",methods=["POST"])
def add_tasks():
    data=request.get_json()

    task={
        "ID":len(tasks)+1,
        "Title":data["Title"]
    }

    tasks.append(task)
    return jsonify(task)

@app.route("/tasks/<int:ID>",methods=["PUT"])
def update_tasks(ID):
    data=request.get_json()

    for task in tasks:
        if task["ID"]==ID:
            task["Title"]=data["Title"]
            return jsonify(task)
        
    return jsonify({"Error":"Task not found."}),404

@app.route("/tasks/<int:ID>",methods=["DELETE"])
def delete_tasks(ID):
    for task in tasks:
        if task["ID"]==ID:
            tasks.remove(task)
            return jsonify({"message":"Task Deleted."})
        
    return jsonify({"Error":"Task not found."})

if __name__=="__main__":
    app.run(debug=True)
