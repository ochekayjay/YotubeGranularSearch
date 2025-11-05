from flask import Flask,jsonify,request
import psycopg2
from sklearn.metrics.pairwise import cosine_similarity
import openai
import pandas as pd
import numpy as np
import requests
import json


app = Flask(__name__)

open_ai_key = '###opan-ai#key'

@app.route('/fetchrecords')
def index():
    conn = psycopg2.connect(
    host='host.docker.internal',
    user='kestra',
    database='youtubeDatabase',
    password='k3str4'
    )

    cur = conn.cursor()
    cur.execute("SELECT id,starttime,endtime,theme,chunk,publisheddate,title,url,thumbnail FROM public.themedtable")
    listOfCols = ['id','starttime','endtime','theme','chunk','publisheddate','title','url','thumbnail']
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify({'columns':listOfCols,'data':rows})


@app.route('/fetchlawdata')
def fetchlawdata():
    conn = psycopg2.connect(
    host='host.docker.internal',
    user='kestra',
    database='youtubeDatabase',
    password='k3str4'
    )

    cur = conn.cursor()
    cur.execute("SELECT id,starttime,endtime,theme,chunk,publisheddate,title,url,thumbnail FROM public.legaltable")
    listOfCols = ['id','starttime','endtime','theme','chunk','publisheddate','title','url','thumbnail']
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify({'columns':listOfCols,'data':rows})


@app.route('/findLawSimilarity')
def findLawSimilarity():
    conn = psycopg2.connect(
    host='host.docker.internal',
    user='kestra',
    database='youtubeDatabase',
    password='k3str4'
    )

    question = request.args.get('question')

    client = openai.OpenAI(api_key=open_ai_key)

    def get_embedding(text, model="text-embedding-ada-002"):
        response = client.embeddings.create(
            input=[text],
            model=model,
        )
        return response.data[0].embedding

    cur = conn.cursor()
    cur.execute("SELECT id,chunkvector FROM public.lawgranulartable")
    chunVecCols = ['id','chunkvector']
    chunkVectorList = cur.fetchall()
    rowList = [row[1] for row in chunkVectorList]
    floatRowList = [[float(val) for val in row] for row in rowList]
    paragraph_embeddings = np.array(floatRowList, dtype=np.float32)

    question_embedding = get_embedding(question)
    similarities = cosine_similarity([question_embedding], paragraph_embeddings)[0]
    vectorDataFrame = pd.DataFrame(data=chunkVectorList, columns=chunVecCols)
    vectorDataFrame['similarityScore'] = list(similarities)
    vectorDataFrameChunked = vectorDataFrame.sort_values('similarityScore',ascending=False).head()
    topIds = list(vectorDataFrameChunked['id'])

    cur.execute("SELECT id,starttime,endtime,theme,chunk,publisheddate,title,url,thumbnail FROM public.lawgranulartable WHERE id IN %s",  (tuple(topIds),) )
    listOfCols = ['id','starttime','endtime','theme','chunk','publisheddate','title','url','thumbnail']
    similarityValues = cur.fetchall()

    cur.close()
    conn.close()
    return jsonify({'columns':listOfCols,'data':similarityValues})



@app.route('/fetchTailoringRecords')
def fetchTailoringRecords():
    conn = psycopg2.connect(
    host='host.docker.internal',
    user='kestra',
    database='youtubeDatabase',
    password='k3str4'
    )

    cur = conn.cursor()
    cur.execute("SELECT id,starttime,endtime,theme,chunk,publisheddate,title,url,thumbnail FROM public.tailoringtable")
    listOfCols = ['id','starttime','endtime','theme','chunk','publisheddate','title','url','thumbnail']
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify({'columns':listOfCols,'data':rows})


@app.route('/findTailoringSimilarity')
def findTailoringSimilarity():
    conn = psycopg2.connect(
    host='host.docker.internal',
    user='kestra',
    database='youtubeDatabase',
    password='k3str4'
    )

    question = request.args.get('question')

    client = openai.OpenAI(api_key=open_ai_key)

    def get_embedding(text, model="text-embedding-ada-002"):
        response = client.embeddings.create(
            input=[text],
            model=model,
        )
        return response.data[0].embedding

    cur = conn.cursor()
    cur.execute("SELECT id,chunkvector FROM public.tailoringtable")
    chunVecCols = ['id','chunkvector']
    chunkVectorList = cur.fetchall()
    rowList = [row[1] for row in chunkVectorList]
    floatRowList = [[float(val) for val in row] for row in rowList]
    paragraph_embeddings = np.array(floatRowList, dtype=np.float32)

    question_embedding = get_embedding(question)
    similarities = cosine_similarity([question_embedding], paragraph_embeddings)[0]
    vectorDataFrame = pd.DataFrame(data=chunkVectorList, columns=chunVecCols)
    vectorDataFrame['similarityScore'] = list(similarities)
    vectorDataFrameChunked = vectorDataFrame.sort_values('similarityScore',ascending=False).head()
    topIds = list(vectorDataFrameChunked['id'])

    cur.execute("SELECT id,starttime,endtime,theme,chunk,publisheddate,title,url,thumbnail FROM public.tailoringtable WHERE id IN %s",  (tuple(topIds),) )
    listOfCols = ['id','starttime','endtime','theme','chunk','publisheddate','title','url','thumbnail']
    similarityValues = cur.fetchall()

    cur.close()
    conn.close()
    return jsonify({'columns':listOfCols,'data':similarityValues})


@app.route('/breakdownVideo')
def breakDownVideo():
    try:
        if requests.args.videoUrl:
            params = requests.args.get.videoUrl
            response  = requests.post('http://localhost:8080/api/v1/executions/webhook/youtubeproject/triggeredFlow/abcdefg',
                          data={"videoUrl":params})
            
            if response.status_code == 200:
                return jsonify({"message": "Flow triggered successfully", "details": response.json()}), 200
            else:
                return jsonify({
                    "error": "Failed to trigger downstream flow",
                    "status": response.status_code,
                    "response": response.text
                }), 500

    except Exception as e:
        return jsonify({"error": "Internal server error", "details": str(e)}), 500
    


@app.route('/callBrokenVid')
def callBrokenVid():
    conn = psycopg2.connect(
    host='host.docker.internal',
    user='kestra',
    database='youtubeDatabase',
    password='k3str4'
    )

    cur = conn.cursor()
    cur.execute("SELECT id,starttime,endtime,theme,chunk,publisheddate,title,url,thumbnail FROM public.brokenTable")
    listOfCols = ['id','starttime','endtime','theme','chunk','publisheddate','title','url','thumbnail']
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify({'columns':listOfCols,'data':rows})


@app.route('/findSimilarity')
def similarity():
    conn = psycopg2.connect(
    host='host.docker.internal',
    user='kestra',
    database='youtubeDatabase',
    password='k3str4'
    )

    question = request.args.get('question')

    client = openai.OpenAI(api_key=open_ai_key)

    def get_embedding(text, model="text-embedding-ada-002"):
        response = client.embeddings.create(
            input=[text],
            model=model,
        )
        return response.data[0].embedding

    cur = conn.cursor()
    cur.execute("SELECT id,chunkvector FROM public.themedtable")
    chunVecCols = ['id','chunkvector']
    chunkVectorList = cur.fetchall()
    rowList = [row[1] for row in chunkVectorList]
    floatRowList = [[float(val) for val in row] for row in rowList]
    paragraph_embeddings = np.array(floatRowList, dtype=np.float32)

    question_embedding = get_embedding(question)
    similarities = cosine_similarity([question_embedding], paragraph_embeddings)[0]
    vectorDataFrame = pd.DataFrame(data=chunkVectorList, columns=chunVecCols)
    vectorDataFrame['similarityScore'] = list(similarities)
    vectorDataFrameChunked = vectorDataFrame.sort_values('similarityScore',ascending=False).head()
    topIds = list(vectorDataFrameChunked['id'])

    cur.execute("SELECT id,starttime,endtime,theme,chunk,publisheddate,title,url,thumbnail FROM public.themedtable WHERE id IN %s",  (tuple(topIds),) )
    listOfCols = ['id','starttime','endtime','theme','chunk','publisheddate','title','url','thumbnail']
    similarityValues = cur.fetchall()

    cur.close()
    conn.close()
    return jsonify({'columns':listOfCols,'data':similarityValues})
    

    
    
    

    # Compute cosine similarity



   

if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0')