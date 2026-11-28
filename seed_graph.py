import os
from neo4j import GraphDatabase

URI = os.environ.get("NEO4J_URI", "bolt://localhost:7687")
USER = os.environ.get("NEO4J_USER", "neo4j")
PASSWORD = os.environ.get("NEO4J_PASSWORD")
if not PASSWORD:
    raise SystemExit("Set NEO4J_PASSWORD first.")

CONCEPTS = [
    ("Linear Algebra", 1, "Vectors and matrices"),
    ("Calculus Basics", 1, "Limits and derivatives"),
    ("Derivatives", 2, "Rate of change"),
    ("Cost Functions", 2, "Measuring model error"),
    ("Gradient Descent", 2, "Optimization algorithm"),
    ("Backpropagation", 3, "Training neural networks"),
    ("Neural Networks", 3, "Deep learning models"),
    ("Regularization", 2, "Preventing overfitting"),
    ("Statistics Basics", 1, "Probability distributions"),
    ("Machine Learning", 2, "Pattern recognition"),
    ("Supervised Learning", 2, "Learning from labeled data"),
]
REQUIRES = [
    ("Gradient Descent", "Derivatives"),
    ("Gradient Descent", "Linear Algebra"),
    ("Backpropagation", "Gradient Descent"),
    ("Neural Networks", "Backpropagation"),
    ("Regularization", "Gradient Descent"),
]
MASTERED = [("test_student", "Linear Algebra", 0.95), ("test_student", "Derivatives", 0.90)]

driver = GraphDatabase.driver(URI, auth=(USER, PASSWORD))
with driver.session() as s:
    s.run("CREATE CONSTRAINT concept_name IF NOT EXISTS FOR (c:Concept) REQUIRE c.name IS UNIQUE")
    s.run("CREATE CONSTRAINT unique_student_id IF NOT EXISTS FOR (s:Student) REQUIRE s.id IS UNIQUE")
    for name, diff, desc in CONCEPTS:
        s.run("MERGE (c:Concept {name:$n}) SET c.difficulty=$d, c.description=$x", n=name, d=diff, x=desc)
    for a, b in REQUIRES:
        s.run("MATCH (a:Concept {name:$a}), (b:Concept {name:$b}) MERGE (a)-[:REQUIRES]->(b)", a=a, b=b)
    s.run("MERGE (s:Student {id:'test_student'}) SET s.name='Test Learner', s.level='beginner'")
    for sid, cname, score in MASTERED:
        s.run("MATCH (s:Student {id:$sid}), (c:Concept {name:$c}) "
            "MERGE (s)-[m:MASTERED]->(c) SET m.score=$sc, m.date=datetime()",
            sid=sid, c=cname, sc=score)
driver.close()
print("Knowledge graph seeded: 11 concepts, 5 prerequisites, 1 demo student.")