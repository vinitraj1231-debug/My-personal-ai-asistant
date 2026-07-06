import psycopg2
from pymongo import MongoClient
from cassandra.cluster import Cluster
import os

class DatabaseManager:
    def __init__(self):
        # PostgreSQL
        self.pg_conn = None
        # MongoDB
        self.mongo_client = None
        # Cassandra
        self.cassandra_session = None

    def connect_postgres(self):
        self.pg_conn = psycopg2.connect(
            host=os.getenv('POSTGRES_HOST', 'localhost'),
            database=os.getenv('POSTGRES_DB', 'ai_db'),
            user=os.getenv('POSTGRES_USER', 'postgres'),
            password=os.getenv('POSTGRES_PASSWORD', 'password')
        )
        return self.pg_conn

    def connect_mongo(self):
        self.mongo_client = MongoClient(
            os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
        )
        return self.mongo_client

    def connect_cassandra(self):
        cluster = Cluster([os.getenv('CASSANDRA_HOST', 'localhost')])
        self.cassandra_session = cluster.connect()
        return self.cassandra_session
