from flask import Flask, render_template, request
app = Flask(__name__)
import json
import pickle
import sqlite3

@app.route("/")
def home():
    return render_template("index.html")




@app.route("/carprice.html",methods = ["GET","POST"])
def predict():
    if request.method == "POST":
        make = request.form.get("make")
        model = request.form.get("model")
        year = request.form.get("year")
        kms_driven = request.form.get("kms_driven")
        fuel = request.form.get("fuel")
        reg_city = request.form.get("registration_city")
        car_doc = request.form.get("car_documents")
        assembly = request.form.get("assembly")
        transmission = request.form.get("transmission")
        import os
        base_path = os.path.dirname(os.path.abspath(__file__))
        encdata_path = os.path.join(base_path, "encdata.json")
        model_path = os.path.join(base_path, "model.pickle")
        
        print(make,model,year,kms_driven,fuel,reg_city,car_doc,assembly,transmission)
        with open(encdata_path,"r") as file:
            data = json.load(file)
        mkenc = int(data["Make"][make])
        mdlenc = int(data["Model"][model])
        flenc = int(data["Fuel"][fuel])
        rgctenc = int(data["Registration city"][reg_city])
        cardcdnc = int(data["Car documents"][car_doc])
        assenc = int(data["Assembly"][assembly])
        trenc = int(data["Transmission"][transmission])
        print(mkenc,mdlenc,flenc,rgctenc,cardcdnc,assenc,trenc)
        # File is already closed after with block, no need to call file.close() explicitly if using with, 
        # but the original code had it outside? Ah wait, 'with' handles close.
        # Original code:
        # with open("encdata.json","r") as file:
        #     data = json.load(file)
        # ... logic ...
        # file.close() <--- This was redundant and actually incorrect indentation in original if it was inside 'if', 
        # but here it is fine to remove it as 'with' handles it.
        
        with open(model_path,"rb") as model_file:
            mymodel = pickle.load(model_file)
        res = mymodel.predict([[int(year),int(kms_driven),mkenc,mdlenc,flenc,rgctenc,cardcdnc,assenc,trenc]])
        print(res[0])
        return render_template("result.html",car_price = "Rs "+str(int(res[0]*0.3)))
    else:
        return render_template("predict.html")




if __name__ == '__main__':
    app.run(host="0.0.0.0",port="5050")