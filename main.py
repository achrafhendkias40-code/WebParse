# import packages
import requests
import re
from toolbox import Url

# highlight
print('code is tested with alpha code official website\n')

# call url
code_alpha = Url('https://www.codealpha.tech/')

# verify api call:
if code_alpha.status_code == 200:
    print('api called successfully!')
else:
    print('error calling, try again')

# fetch title
title = code_alpha.get_title()
print('\nhere is your web title:', title)