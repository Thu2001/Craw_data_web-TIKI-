import pandas as pd
import requests
import time
import random
from tqdm import tqdm

cookies = {
    'TIKI_GUEST_TOKEN': 'uPgt4lo2qKpwIYyLhvZNVXncx7QRdU8T',
    'TOKENS':'{%22access_token%22:%22uPgt4lo2qKpwIYyLhvZNVXncx7QRdU8T%22%2C%22expires_in%22:157680000%2C%22expires_at%22:1915549531888%2C%22guest_token%22:%22uPgt4lo2qKpwIYyLhvZNVXncx7QRdU8T%22}',
    '_trackity': '3b26448d-6d65-2fd8-e45b-984b28378869',
    'amp_99d374': 'eSc-_0HT1um7cb57E7dwA0...1enloc6a2.1enlohtdv.3.2.5',
    'amp_99d374_tiki.vn': 'eSc-_0HT1um7cb57E7dwA0...1enloc6a2.1enlocds8.0.1.1',
    '_gcl_au': '1.1.559117409.1605974236',
    '_ants_utm_v2': '',
    '_pk_id.638735871.2fc5': 'b92ae025fbbdb31f.1605974236.1.1605974420.1605974236.',
    '_pk_ses.638735871.2fc5': '*',
    '_ga_NKX31X43RV': 'GS1.1.1605974235.1.1.1605974434.0',
    '_ga': 'GA1.1.657946765.1605974236',
    'ai_client_id': '11935756853.1605974227',
    'an_session': 'zizkzrzjzlzizqzlzqzjzdzizizqzgzmzkzmzlzrzmzgzdzizlzjzmzqzkznzhzhzkzdzhzdzizlzjzmzqzkznzhzhzkzdzizlzjzmzqzkznzhzhzkzdzjzdzhzqzdzizd2f27zdzjzdzlzmzmznzq',
    'au_aid': '11935756853',
    'dgs': '1605974411%3A3%3A0',
    'au_gt': '1605974227146',
    '_ants_services': '%5B%22cuid%22%5D',
    '__admUTMtime': '1605974236',
    '__iid': '749',
    '__su': '0',
    '_bs': 'bb9a32f6-ab13-ce80-92d6-57fd3fd6e4c8',
    '_gid': 'GA1.2.867846791.1605974237',
    '_fbp': 'fb.1.1605974237134.1297408816',
    '_hjid': 'f152cf33-7323-4410-b9ae-79f6622ebc48',
    '_hjFirstSeen': '1',
    '_hjIncludedInPageviewSample': '1',
    '_hjAbsoluteSessionInProgress': '0',
    '_hjIncludedInSessionSample': '1',
    'tiki_client_id': '657946765.1605974236',
    '__gads': 'ID=ae56424189ecccbe-227eb8e1d6c400a8:T=1605974229:RT=1605974229:S=ALNI_MZFWYf2BAjzCSiRNLC3bKI-W_7YHA',
    'proxy_s_sv': '1605976041662',
    'TKSESSID': '8bcd49b02e1e16aa1cdb795c54d7b460',
    'TIKI_RECOMMENDATION': '21dd50e7f7c194df673ea3b717459249',
    '_gat': '1',
    'cto_bundle': 'i6f48l9NVXNkQmJ6aEVLcXNqbHdjcVZoQ0k2clladUF2N2xjZzJ1cjR6WG43UTVaRmglMkZXWUdtRnJTNHZRbmQ4SDAlMkZwRFhqQnppRHFxJTJCSEozZXBqRFM4ZHVxUjQ2TmklMkJIcnhJd3luZXpJSnBpcE1nJTNE',
    'TIKI_RECENTLYVIEWED': '58259141',

    'delivery_zone':'Vk4wNTQwMTIwMDQ=',
    '_ga':'GA1.1.1210574346.1757869532',
    '_gcl_au':'1.1.1065828019.1757869536',
    '_hjSession_522327':'eyJpZCI6Ijk4NDFlOTdhLWIwZDgtNDNlMC1hMmE4LTVmYzg5NWEyMmY0OSIsImMiOjE3NTc4Njk1MzU4MDEsInMiOjAsInIiOjAsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjoxLCJzcCI6MH0=',
    '_tt_enable_cookie':'1',
    '_ttp':'01K54K0WZ8CFCBYF50TW8VCYMW_.tt.1',
    '_fbp':'fb.1.1757869536657.473648124647079515',
    'tiki_client_id':'1210574346.1757869532',
    '_hjSessionUser_522327':'eyJpZCI6ImVjOTEzNWUyLWQwOGUtNWZkZC1hYWRmLTBmYTk3YjRjMWU5ZSIsImNyZWF0ZWQiOjE3NTc4Njk1MzU4MDAsImV4aXN0aW5nIjp0cnVlfQ==',
    'ttcsid':'1757873820076::aszifjujvRFzZJlAeZZ6.2.1757875615062',
    'ttcsid_D031T03C77UFNM54TPR0':'1757873819408::ltsngkMluOBOrifxr5AS.2.1757875615269',
    '_ga_S9GLR1RQFJ':'GS2.1.s1757873837$o2$g1$t1757875807$j59$l0$h0',
    'amp_99d374':'IV03UbwleiiswO7pm6xwbT...1j54n3kit.1j54p0doi.12.1n.2p'
}

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'vi-VN,vi;q=0.8,en-US;q=0.5,en;q=0.3',
    'Referer': 'https://tiki.vn/dien-thoai-samsung-galaxy-a16-8gb-128gb-da-kich-hoat-bao-hanh-dien-tu-hang-chinh-hang-p276614493.html?itm_campaign=CTP_YPD_TKA_PLA_UNK_ALL_UNK_UNK_UNK_UNK_X.306391_Y.1888711_Z.4017758_CN.Samsung-l-A16-LTE&itm_medium=CPC&itm_source=tiki-ads&spid=276615090',
    'x-guest-token': 'uPgt4lo2qKpwIYyLhvZNVXncx7QRdU8T',
    'Connection': 'keep-alive',
    'TE': 'Trailers',
}

params = (
    ('platform', 'web'),
    ('spid', 276615090)
    #('include', 'tag,images,gallery,promotions,badges,stock_item,variants,product_links,discount_tag,ranks,breadcrumbs,top_features,cta_desktop'),
)

def parser_product(json):
    d = dict()
    d['id'] = json.get('id')
    d['sku'] = json.get('sku')
    d['short_description'] = json.get('short_description')
    d['price'] = json.get('price')
    d['list_price'] = json.get('list_price')
    d['price_usd'] = json.get('price_usd')
    d['discount'] = json.get('discount')
    d['discount_rate'] = json.get('discount_rate')
    d['review_count'] = json.get('review_count')
    d['order_count'] = json.get('order_count')
    d['inventory_status'] = json.get('inventory_status')
    d['is_visible'] = json.get('is_visible')
    d['stock_item_qty'] = json.get('stock_item', {}).get('qty')
    d['stock_item_max_sale_qty'] = json.get('stock_item', {}).get('max_sale_qty')
    d['product_name'] = json.get('meta_title')
    d['brand_id'] = json.get('brand', {}).get('id')
    d['brand_name'] = json.get('brand', {}).get('name')
    
    return d

df_id = pd.read_csv('/Users/thuantran/Desktop/craw_jpynb/Craw_web_e-commerce/product_id_ncds.csv')
p_ids = df_id.id.to_list()

result = []
for pid in tqdm(p_ids, total=len(p_ids)):
    try:
        response = requests.get('https://tiki.vn/api/v2/products/{}'.format(pid), headers=headers, params=params, cookies=cookies)
        
        # Thêm bước kiểm tra status code và nội dung phản hồi
        response.raise_for_status() # Báo lỗi nếu status code là lỗi
        
        print('Crawl data {} success !!!'.format(pid))
        
        # Thử chuyển đổi sang JSON
        data = response.json()
        result.append(parser_product(data))
        
    except JSONDecodeError as e:
        print(f"Lỗi JSONDecodeError với product ID {pid}: {e}")
        # In ra nội dung phản hồi để xem nó không phải JSON
        print(f"Nội dung lỗi: {response.text}")
        
    except requests.exceptions.RequestException as e:
        print(f"Lỗi khi gửi yêu cầu với product ID {pid}: {e}")
    
    time.sleep(random.randrange(3, 5))
    
df_product = pd.DataFrame(result)
df_product.to_csv('crawled_data_ncds.csv', index=False)