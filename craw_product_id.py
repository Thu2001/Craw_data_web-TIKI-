import requests
import time
import random
import pandas as pd

cookies = {
    'TIKI_GUEST_TOKEN': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJjdXN0b21lcklkIjoiZDYxY2EwYzItY2E3My00Y2YyLTg3YjItYjY4YjYzY2QyYzM0Iiwic2Vzc2lvbklkIjoiMTY4NTU0MTI3OTg0MiIsImlhdCI6MTY4NTU0MTI3OX0.8v7mXh5r5Hk1bX6HfX7v1cX9cX9cX9cX9cX9c',
    'TOKENS': '{%22access_token%22:%22uPgt4lo2qKpwIYyLhvZNVXncx7QRdU8T%22%2C%22expires_in%22:157680000%2C%22expires_at%22:1915549531888%2C%22guest_token%22:%22uPgt4lo2qKpwIYyLhvZNVXncx7QRdU8T%22}',
    '_trackity': '3b26448d-6d65-2fd8-e45b-984b28378869e',
    'delivery_zone': 'Vk4wNTQwMTIwMDQ',
    '_ga':'GA1.1.1210574346.1757869532',
    '_gcl_au':'1.1.1065828019.1757869536',
    '_hjSession_522327':'eyJpZCI6Ijk4NDFlOTdhLWIwZDgtNDNlMC1hMmE4LTVmYzg5NWEyMmY0OSIsImMiOjE3NTc4Njk1MzU4MDEsInMiOjAsInIiOjAsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjoxLCJzcCI6MH0=',
    '_tt_enable_cookie':'1; _ttp=01K54K0WZ8CFCBYF50TW8VCYMW_.tt.1',
    '_fbp':'fb.1.1757869536657.473648124647079515',
    'tiki_client_id':'1210574346.1757869532',
    '_hjSessionUser_522327':'eyJpZCI6ImVjOTEzNWUyLWQwOGUtNWZkZC1hYWRmLTBmYTk3YjRjMWU5ZSIsImNyZWF0ZWQiOjE3NTc4Njk1MzU4MDAsImV4aXN0aW5nIjp0cnVlfQ==',
    'ttcsid':'1757873820076::aszifjujvRFzZJlAeZZ6.2.1757873820076',
    'ttcsid_D031T03C77UFNM54TPR0':'1757873819408::ltsngkMluOBOrifxr5AS.2.1757873823592',
    '_ga_S9GLR1RQFJ':'GS2.1.s1757873837$o2$g0$t1757873837$j60$l0$h0',
    'amp_99d374':'IV03UbwleiiswO7pm6xwbT...1j54n3kit.1j54n4627.l.s.1h'
}

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 6.3; Win64; x64; rv:83.0) Gecko/20100101 Firefox/83.0',
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'en-US,en;q=0.9,vi;q=0.8',
    'Referer': 'https://tiki.vn/dien-thoai-smartphone/c1795',
    'x-guest-token': 'uPgt4lo2qKpwIYyLhvZNVXncx7QRdU8T',
    'Connection': 'keep-alive',
    'TE': 'Trailers',
}

params = {
    'limit': '40',
    'include': 'advertisement',
    'version': 'home-persionalized',
    'aggregations': '2',
    'trackity_id': '3b26448d-6d65-2fd8-e45b-984b28378869',
    'category': '1795',
    'page': '1',
    'src': 'c1883',
    'urlKey':  'dien-thoai-smartphone',
}

product_id = []
for i in range(1, 11):
    params['page'] = i
    # Uncomment the cookies parameter to include the necessary authentication
    response = requests.get('https://tiki.vn/api/personalish/v1/blocks/listings', headers=headers, params=params, cookies=cookies)
    
    if response.status_code == 200:
        print(f'Request successful for page {i}!')
        for record in response.json().get('data'):
            product_id.append({'id': record.get('id')})
    else:
        print(f'Request failed for page {i} with status code: {response.status_code}')
        print(response.text) # This will print the error message from the server

    time.sleep(random.randrange(3, 10))

df = pd.DataFrame(product_id)
df.to_csv('product_id_ncds.csv', index=False)
