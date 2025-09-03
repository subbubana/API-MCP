# This code sample uses the 'requests' library:
# http://docs.python-requests.org
import requests
from requests.auth import HTTPBasicAuth
import json

# url = "https://raosupriya350.atlassian.net/rest/api/3/project"
# url = "https://raosupriya350.atlassian.net/rest/api/3/project" -- GET all projects

auth = HTTPBasicAuth("raosupriya350@gmail.com", "ATATT3xFfGF0N1Q5DpSHnjBLJo5ldTTnAtDyVmhQTo_c44m5X-CWG2Kb0DEdgE_Wg1tTkUgqHY_25TlEJa__OzBCI_yXO_yLZQA-kvY9frz7VWVORMGbIshU8hqZXWoMrP7Tlddm9TGLiKfq_ope4RVZFfdltFHYg9AtsS3VD4kF5sZ-mu4n6d4=9B5BBEA8")
####CREATE AN ISSUE######
# url = "https://raosupriya350.atlassian.net/rest/api/3/issue"
# url = "https://raosupriya350.atlassian.net/rest/api/3/issuetype"

headers_post = {
  "Accept": "application/json",
  "Content-Type": "application/json"
}

headers_put = headers_post
headers_get = {
  "Accept": "application/json"
}

# response_get = requests.request(
#    "GET",
#    url,
#    headers=headers_get,
#    auth=auth
# )


# print(json.dumps(json.loads(response_get.text), sort_keys=True, indent=4, separators=(",", ": ")))

####CREATE AN ISSUE######
# url = "https://raosupriya350.atlassian.net/rest/api/3/issue"
#payload to create an issue
# payload = json.dumps({
#   "fields": {
#     "project": {
#       "id": "10000"
#     },
#     "issuetype": {
#       "id": "10003"
#     },
#     "summary": "This is my new Task from the API"
#   }
# })

# response_post = requests.request(
#    "POST",
#    url,
#    data=payload,
#    headers=headers_post,
#    auth=auth
# )

# print(json.dumps(json.loads(response_post.text), sort_keys=True, indent=4, separators=(",", ": ")))

####To update an issue######
# url = "https://your-domain.atlassian.net/rest/api/3/issue/{issueIdOrKey}"
url = "https://raosupriya350.atlassian.net/rest/api/3/issue/10068" 

# payload = json.dumps({
#   "fields": {
#     "summary": "Updated summary based on further investigation",
#     "description": {
#       "type": "doc",
#       "version": 1,
#       "content": [
#         {
#           "type": "paragraph",
#           "content": [
#             {
#               "text": "The bug seems to be in the order processing module, specifically in how it handles tax calculations. We need to review the logic.",
#               "type": "text"
#             }
#           ]
#         }
#       ]
#     }
#   }
# })

##payload to add labels to the issue
# payload = json.dumps({
#   "fields": {
#     "duedate": "2025-09-30"
#   },
#   "update": {
#     "labels": [
#       {
#         "add": "urgent"
#       },
#       {
#         "add": "backend"
#       }
#     ]
#   }
# })

# payload = json.dumps({
#   # "fields": {
#   #   "assignee": {
#   #     "id": "5b109f2e9729b51b54dc274d"
#   #   }
#   # },
#   "update": {
#     "comment": [
#       {
#         "add": {
#           "body": {
#             "type": "doc",
#             "version": 1,
#             "content": [
#               {
#                 "type": "paragraph",
#                 "content": [
#                   {
#                     "text": "Thanks for resolving the issue.",
#                     "type": "text"
#                   }
#                 ]
#               }
#             ]
#           }
#         }
#       }
#     ]
#   }
# })

##GET ISSUE COMMENT##
url = "https://raosupriya350.atlassian.net/rest/api/3/issue/10068/comment"
response_put = requests.request(
   "GET",
   url,
  #  data=payload,
   headers=headers_get,
   auth=auth
)
print(response_put.status_code) ##For PUT and DELETE, you will not have any response body, so you need to check the status code to see if the request was successful

print(json.dumps(json.loads(response_put.text), sort_keys=True, indent=4, separators=(",", ": ")))
