import socket
import pandas as pd
import json

df = pd.read_csv("imdb_ratings.csv")

part = df.iloc[2*len(df)//3:]
local_sum = part["rating"].sum()
local_count = part["rating"].count()

data = {"sum": float(local_sum), "count": int(local_count)}

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 6000))
client.send(json.dumps(data).encode())
client.close()

print("Node 3 sent data")
