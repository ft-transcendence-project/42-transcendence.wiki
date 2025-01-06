from diagrams import Cluster, Diagram, Edge
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.network import Nginx
from diagrams.elastic.elasticsearch import ElasticSearch, LogStash, Kibana
from diagrams.programming.framework import Django
from diagrams.programming.language import NodeJS
from diagrams.onprem.compute import Server

with Diagram(name="42Pong Web Service Architecture", show=False):
    ingress = Nginx("ingress")

    with Cluster("Backend Services Cluster"):
        gameplay = Django("gameplay_service")
        account = Django("account_service")
        tournament = Django("tournament_service")
        backend = [account, tournament, gameplay]
    
    frontend = NodeJS("frontend")

    with Cluster("Sessions"):
        primary = Redis("session")
        gameplay >> Edge(color="brown") >> primary

    with Cluster("Databases"):
        gameplay_service_db = PostgreSQL("gameplay_service_db")
        account_service_db = PostgreSQL("account_service_db")
        tournament_service_db = PostgreSQL("tournament_service_db")
        gameplay >> Edge(color="black") >> gameplay_service_db
        account >> Edge(color="black") >> account_service_db
        tournament >> Edge(color="black") >> tournament_service_db
    
    with Cluster("Blockchain"):
        ganache = Server("Ganache")
        truffle = Server("Truffle")
        ganache << Edge(color="gray") >> truffle

    with Cluster("ELK Stack"):
        aggregator = LogStash("logs")
        aggregator >> Edge(label="parse") >> Kibana("metrics") >> Edge(color="black", style="bold") >> ElasticSearch("data")

    ingress >> Edge(color="darkgreen") << frontend
    ingress >> Edge(color="darkgreen") << backend >> Edge(color="darkorange") >> aggregator
    tournament >> Edge(color="gray") >> ganache
