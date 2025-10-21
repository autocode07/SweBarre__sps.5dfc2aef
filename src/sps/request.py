import requests
import sys
import json


headers = {"Accept": "application/vnd.scc.suse.com.v4+json"}


def fetch(url):
    """TODO: Implement this function"""
    response = requests.get(url, headers=headers)
    return response
