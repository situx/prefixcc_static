import json
import os

allprefixes={}
with open("all.json","r") as f:
    json.load(f)

targetfolder="docs/"
for key in allprefixes:
    os.makedirs(targetolder+key)
    with open(targetfolder+key+"/index.json","w") as f:
        json.dump(f,{key:allprefixes[key]})
    with open(targetfolder+key+"index.html") as f:
        f.write("<html><head><title>Namespace: "+str(key)+"</title></head><body><h1>"+str(key)+"</h1>") 
        f.write("<ul><li><a href=\""+str(allprefixes[key])+"\">"+str(allprefixes[key])+"</a></li></ul><input id=\"uri\" type=\"text\" size=\"38\"/><button id=\"submit\">Submit</button></body></html>")