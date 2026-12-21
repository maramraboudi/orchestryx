
import json
import os
from sqlalchemy import create_engine, text

DB_URL = os.environ["DATABASE_URL"]
engine = create_engine(DB_URL)

query = """
SELECT id, template_id, status, secrets_key, ecs_private_ip 
FROM lab_instances 
ORDER BY started_at DESC 
LIMIT 5
"""

with engine.connect() as conn:
    result = conn.execute(text(query))
    rows = [dict(row._mapping) for row in result]
    print(json.dumps(rows, indent=2, default=str))
