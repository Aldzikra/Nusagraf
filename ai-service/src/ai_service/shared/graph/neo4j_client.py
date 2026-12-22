from typing import Any, override
from neo4j import Driver, GraphDatabase

class Neo4jClient:
    @override
    def __init__(self, neo4j_uri: str, neo4j_user: str, neo4j_password: str, neo4j_db: str = "neo4j") -> None:
            self._driver: Driver = GraphDatabase.driver(uri=neo4j_uri, auth=(neo4j_user, neo4j_password))
            self._database = neo4j_db

    @property
    def driver(self) -> Driver:
        return self._driver

    def query(self, cypher: str, params: dict[str, Any] | None = None) -> list[dict[str, Any]]:
        records, _, _ = self._driver.execute_query(cypher, parameters_=params or {}, database_=self._database)
        return [record.data() for record in records]

    def close(self) -> None:
        self._driver.close()