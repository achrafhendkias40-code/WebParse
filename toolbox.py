import requests
import re

class Url():
    def __init__(self, url):
        self.url = url
        self.status_code = requests.get(url).status_code
        self.html = requests.get(url).text

    def get_title(self):
        pattern = '<title>(.*?)</title>'
        result = re.findall(pattern, self.html)
        title = result[0]
        return title