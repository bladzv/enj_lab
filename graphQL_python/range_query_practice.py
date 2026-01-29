"""Practice script: example of iterating ranges and querying the GraphQL API.
"""

import json

data = """
{
    "GetTransactions": {
      "totalCount": 18,
      "pageInfo": {
        "endCursor": "",
        "hasNextPage": false,
        "hasPreviousPage": false,
        "startCursor": ""
      },
      "edges": [
        {
          "node": {
            "id": 141416
          }
        },
        {
          "node": {
            "id": 141415
          }
        },
        {
          "node": {
            "id": 141414
          }
        },
        {
          "node": {
            "id": 141413
          }
        },
        {
          "node": {
            "id": 141412
          }
        },
        {
          "node": {
            "id": 141411
          }
        },
        {
          "node": {
            "id": 141410
          }
        },
        {
          "node": {
            "id": 141409
          }
        },
        {
          "node": {
            "id": 141408
          }
        },
        {
          "node": {
            "id": 141407
          }
        },
        {
          "node": {
            "id": 141406
          }
        },
        {
          "node": {
            "id": 141405
          }
        },
        {
          "node": {
            "id": 141404
          }
        },
        {
          "node": {
            "id": 141403
          }
        },
        {
          "node": {
            "id": 141402
          }
        },
        {
          "node": {
            "id": 141401
          }
        },
        {
          "node": {
            "id": 141400
          }
        },
        {
          "node": {
            "id": 141399
          }
        }
      ]
    }
  }
"""
  
parsed = json.loads(data)

i = 0
broadcast = []

for i in range(0,parsed['GetTransactions']['totalCount']):
    broadcast.append(f"{parsed['GetTransactions']['edges'][i]['node']['id']}")

ids = ', '.join([
        f"\"{parsed['GetTransactions']['edges'][i]['node']['id']}\""
        for i in range(0,parsed['GetTransactions']['totalCount'])
    ])


print(broadcast)
print(ids)


print("------------")
print([a for a in range(1,10)])
print("------------")
print([f"\"{a}\"" for a in range(1,10)])
print("------------")
print(', '.join([f"\"{a}\"" for a in range (1,20)]))
print("------------")




